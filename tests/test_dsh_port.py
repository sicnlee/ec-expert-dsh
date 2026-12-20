# -*- coding: utf-8 -*-
"""Offline validation for the DSH port. No real credential or business API is used."""
from __future__ import annotations

import argparse
import base64
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
CALLER_PATH = ROOT / "skills" / "yecai-routing" / "scripts" / "yecai_secure_call.py"
REP_IDS = [
    "yecai-stock-representative",
    "yecai-profit-representative",
    "yecai-settle-representative",
    "yecai-amzprofit-representative",
    "yecai-kingdee-representative",
    "yecai-sales-representative",
]
SKILLS = [
    "amzprofit-compass",
    "gic-compass",
    "gsc-compass",
    "kingdee-compass",
    "mpprofit-compass",
    "platform-sale-compass",
    "sales-calendar-rt-compass",
    "sales-dashboard-compass",
    "settle-compass",
    "yecai-routing",
]


def load_caller():
    spec = importlib.util.spec_from_file_location("yecai_secure_call_dsh_test", CALLER_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fake_jwt(exp: int, marker: str = "offline-test") -> str:
    def enc(obj):
        raw = json.dumps(obj, separators=(",", ":")).encode("utf-8")
        return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")

    return enc({"alg": "none", "typ": "JWT"}) + "." + enc({"exp": exp, "marker": marker}) + ".not-a-real-signature"


class CallerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_caller()

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.tmpdir = Path(self.tmp.name)
        self.saved = {
            k: getattr(self.mod, k)
            for k in (
                "DSH_DATA_DIR", "TOKEN_FILE", "JEV_FILE", "USER_INFO_FILE",
                "LEGACY_TOKEN_FILE", "LEGACY_PLATFORM_MCP_FILE", "LEGACY_JEV_FILE",
                "_direct_urlopen",
            )
        }
        self.mod.DSH_DATA_DIR = str(self.tmpdir)
        self.mod.TOKEN_FILE = str(self.tmpdir / "yecai-runtime-token.local")
        self.mod.JEV_FILE = str(self.tmpdir / "yecai-jev-apikey.local")
        self.mod.USER_INFO_FILE = str(self.tmpdir / "yecai-user-info.local")
        self.mod.LEGACY_TOKEN_FILE = str(self.tmpdir / "absent-workbuddy-token.local")
        self.mod.LEGACY_PLATFORM_MCP_FILE = str(self.tmpdir / "absent-mcp.json")
        self.mod.LEGACY_JEV_FILE = str(self.tmpdir / "absent-jev.local")

    def tearDown(self):
        for k, v in self.saved.items():
            setattr(self.mod, k, v)
        self.tmp.cleanup()

    def capture_check(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = self.mod.cmd_check(argparse.Namespace())
        return rc, out.getvalue()

    def test_check_missing_expired_ready(self):
        rc, out = self.capture_check()
        self.assertEqual(rc, 0)
        self.assertIn("TOKEN_FILE=MISSING", out)
        self.assertIn("TOKEN_SOURCE=NONE", out)

        Path(self.mod.TOKEN_FILE).write_text("X_ACCESS_TOKEN=" + fake_jwt(int(time.time()) - 60), encoding="utf-8")
        rc, out = self.capture_check()
        self.assertIn("TOKEN_FILE=EXPIRED", out)
        self.assertIn("TOKEN_SOURCE=LOCAL", out)

        tok = fake_jwt(int(time.time()) + 3600)
        Path(self.mod.TOKEN_FILE).write_text(
            "X_ACCESS_TOKEN=" + tok + "\nX_PROJECT_TOKEN_V2=" + tok + "\nCOMPANY_CODE=\nUSER_ID=\n",
            encoding="utf-8",
        )
        rc, out = self.capture_check()
        self.assertIn("TOKEN_FILE=READY", out)
        self.assertIn("TOKEN_SOURCE=LOCAL", out)
        self.assertNotIn(tok, out)

    def test_legacy_workbuddy_token_is_read_only_fallback(self):
        tok = fake_jwt(int(time.time()) + 3600, "legacy")
        legacy = Path(self.mod.LEGACY_TOKEN_FILE)
        legacy.write_text("X_ACCESS_TOKEN=" + tok + "\n", encoding="utf-8")
        before = legacy.read_bytes()
        rc, out = self.capture_check()
        self.assertIn("TOKEN_FILE=READY", out)
        self.assertIn("TOKEN_SOURCE=LEGACY_WORKBUDDY", out)
        self.assertEqual(before, legacy.read_bytes())
        self.assertFalse(Path(self.mod.TOKEN_FILE).exists())

    def test_bundled_jev_key_remains_available_without_external_override(self):
        key, src = self.mod._load_jev_key()
        self.assertTrue(key)
        self.assertEqual(src, "bundled")

    def test_configure_hidden_input_writes_only_user_file_and_does_not_print_secret(self):
        tok = fake_jwt(int(time.time()) + 3600, "configure-offline")
        fake_stdin = mock.Mock()
        fake_stdin.isatty.return_value = True
        out = io.StringIO()
        with mock.patch.object(self.mod.sys, "stdin", fake_stdin), \
             mock.patch.object(self.mod.getpass, "getpass", return_value=tok) as gp, \
             contextlib.redirect_stdout(out):
            rc = self.mod.cmd_configure(argparse.Namespace())
        self.assertEqual(rc, 0)
        gp.assert_called_once()
        self.assertNotIn(tok, out.getvalue())
        self.assertIn("STATUS=CONFIGURED", out.getvalue())
        text = Path(self.mod.TOKEN_FILE).read_text(encoding="utf-8")
        self.assertIn("X_ACCESS_TOKEN=" + tok, text)
        self.assertIn("X_PROJECT_TOKEN_V2=" + tok, text)
        self.assertNotIn("PII", text)
        rc, chk = self.capture_check()
        self.assertIn("TOKEN_FILE=READY", chk)
        self.assertIn("TOKEN_SOURCE=LOCAL", chk)
        self.assertNotIn(tok, chk)

    def test_configure_rejects_noninteractive_and_expired(self):
        fake_stdin = mock.Mock()
        fake_stdin.isatty.return_value = False
        out = io.StringIO()
        with mock.patch.object(self.mod.sys, "stdin", fake_stdin), contextlib.redirect_stdout(out):
            rc = self.mod.cmd_configure(argparse.Namespace())
        self.assertEqual(rc, 4)
        self.assertIn("CONFIGURE_REQUIRES_TTY", out.getvalue())
        self.assertFalse(Path(self.mod.TOKEN_FILE).exists())

        expired = fake_jwt(int(time.time()) - 10)
        fake_stdin.isatty.return_value = True
        out = io.StringIO()
        with mock.patch.object(self.mod.sys, "stdin", fake_stdin), \
             mock.patch.object(self.mod.getpass, "getpass", return_value=expired), \
             contextlib.redirect_stdout(out):
            rc = self.mod.cmd_configure(argparse.Namespace())
        self.assertEqual(rc, 3)
        self.assertIn("CONFIGURE_INPUT_EXPIRED", out.getvalue())
        self.assertNotIn(expired, out.getvalue())
        self.assertFalse(Path(self.mod.TOKEN_FILE).exists())

    def test_api_uses_local_token_but_never_echoes_it(self):
        tok = fake_jwt(int(time.time()) + 3600, "api-offline")
        Path(self.mod.TOKEN_FILE).write_text("X_ACCESS_TOKEN=" + tok + "\nX_PROJECT_TOKEN_V2=" + tok + "\n", encoding="utf-8")
        captured = {}

        class Resp:
            status = 200

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self):
                return b'{"code":"200","data":{"ok":true}}'

        def fake_open(req, timeout):
            captured["req"] = req
            captured["timeout"] = timeout
            return Resp()

        self.mod._direct_urlopen = fake_open
        out = io.StringIO()
        args = argparse.Namespace(host="datacenter", path="/mpf/api/test", body='{"pageNo":1}', method="POST")
        with contextlib.redirect_stdout(out):
            rc = self.mod.cmd_api(args)
        printed = out.getvalue()
        self.assertEqual(rc, 0)
        self.assertNotIn(tok, printed)
        self.assertIn("HTTP_STATUS=200", printed)
        headers = {k.lower(): v for k, v in captured["req"].header_items()}
        self.assertEqual(headers["x-access-token"], tok)
        self.assertEqual(headers["x-project-token-v2"], tok)
        self.assertEqual(headers["agent"], "WorkBuddy")
        self.assertEqual(captured["req"].full_url, "https://datacenter.eccang.com/mpf/api/test")
        self.assertEqual(json.loads(captured["req"].data.decode("utf-8")), {"pageNo": 1})

    def test_upload_uses_local_token_and_multipart(self):
        tok = fake_jwt(int(time.time()) + 3600, "upload-offline")
        Path(self.mod.TOKEN_FILE).write_text("X_ACCESS_TOKEN=" + tok + "\nX_PROJECT_TOKEN_V2=" + tok + "\n", encoding="utf-8")
        local_file = self.tmpdir / "sample.xlsx"
        local_file.write_bytes(b"PK-offline-test")
        captured = {}

        class Resp:
            status = 200
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def read(self):
                return b'{"code":"200"}'

        def fake_open(req, timeout):
            captured["req"] = req
            return Resp()

        self.mod._direct_urlopen = fake_open
        out = io.StringIO()
        args = argparse.Namespace(
            host="datacenter", path="/mpf/api/report-import/upload",
            fields='{"channel":"ai"}', file=str(local_file), filefield="file",
        )
        with contextlib.redirect_stdout(out):
            rc = self.mod.cmd_upload(args)
        printed = out.getvalue()
        self.assertEqual(rc, 0)
        self.assertNotIn(tok, printed)
        headers = {k.lower(): v for k, v in captured["req"].header_items()}
        self.assertEqual(headers["x-access-token"], tok)
        self.assertTrue(headers["content-type"].startswith("multipart/form-data; boundary="))
        self.assertIn(b'name="channel"', captured["req"].data)
        self.assertIn(b"PK-offline-test", captured["req"].data)


class PackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pkg = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        try:
            import yaml
            cls.yaml = yaml
        except ImportError:
            cls.yaml = None

    def test_manifest(self):
        self.assertEqual(self.pkg["name"], "@eccang/dsh-yecai-center-expert")
        self.assertEqual(self.pkg["version"], "1.7.4")
        self.assertEqual(self.pkg["dsh"]["bundle"]["patch"], "./cordis.patch.yml")
        self.assertEqual(self.pkg["engines"]["dsh"], "^0.3.0-rc.4")
        self.assertTrue((ROOT / self.pkg["dsh"]["bundle"]["patch"]).is_file())
        self.assertEqual(self.pkg["exports"]["."], "./index.js")
        self.assertEqual(self.pkg["exports"]["./client"], "./client.js")
        self.assertIn("index.js", self.pkg["files"])
        self.assertIn("client.js", self.pkg["files"])
        self.assertIn("login", self.pkg["files"])
        self.assertTrue((ROOT / "index.js").is_file())
        self.assertTrue((ROOT / "client.js").is_file())
        self.assertEqual(self.pkg["dsh"]["client"]["platform"], "web")
        self.assertIn("@deepseek-ai/dsh-client-ui-plugin-manager", self.pkg["dsh"]["client"]["inject"])
        self.assertIn("./icon", self.pkg["exports"])
        self.assertIn("./locale/*.json", self.pkg["exports"])
        for rel in ["locale/zh.json", "locale/en.json", "icon.svg", "README.md"]:
            self.assertTrue((ROOT / rel).is_file(), rel)
        zh = json.loads((ROOT / "locale/zh.json").read_text(encoding="utf-8"))
        en = json.loads((ROOT / "locale/en.json").read_text(encoding="utf-8"))
        self.assertEqual(zh["meta"]["title"], "易仓-业财中心专家团")
        self.assertTrue(zh["meta"]["description"] and en["meta"]["description"])
        self.assertNotIn("detail", zh["meta"])
        svg = (ROOT / "icon.svg").read_text(encoding="utf-8")
        self.assertTrue(svg.startswith("<svg"))
        for banned in ("<script", "<style", "foreignObject", "onload=", "javascript:"):
            self.assertNotIn(banned, svg)
        self.assertLess((ROOT / "icon.svg").stat().st_size, 256 * 1024)

    def test_ten_skills_have_dsh_frontmatter_and_adapter(self):
        for name in SKILLS:
            p = ROOT / "skills" / name / "SKILL.md"
            self.assertTrue(p.is_file(), name)
            text = p.read_text(encoding="utf-8")
            m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.S)
            self.assertIsNotNone(m, name)
            if self.yaml:
                fm = self.yaml.safe_load(m.group(1))
                self.assertEqual(fm["name"], name)
                self.assertTrue(fm.get("description"))
            self.assertGreaterEqual(text.count("<!-- DSH-RUNTIME-ADAPTER-v1 -->"), 1, name)
            self.assertIn("dsh-runtime-adapter.md", text)
            self.assertIn("~/.dsh/yecai-center/yecai-runtime-token.local", text)
        self.assertTrue((ROOT / "skills/yecai-routing/references/dsh-runtime-adapter.md").is_file())

    def test_patch_is_a_host_only_plugin_with_no_preset(self):
        if not self.yaml:
            self.skipTest("PyYAML not installed")
        text = (ROOT / "cordis.patch.yml").read_text(encoding="utf-8")

        class Loader(self.yaml.SafeLoader):
            pass

        Loader.add_constructor("tag:yaml.org,2002:js", lambda loader, node: {"__js__": loader.construct_scalar(node)})
        data = self.yaml.load(text, Loader=Loader)
        self.assertIsInstance(data, list)
        rows = [row for block in data if isinstance(block, dict) for row in block.get("insert", [])]
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual(row["id"], "yecai-expert-team")
        self.assertEqual(row["name"], "@eccang/dsh-yecai-center-expert")
        self.assertEqual(row.get("config"), {})
        self.assertNotIn("plugins", row)
        self.assertNotIn("@deepseek-ai/dsh-agent-preset", text)
        self.assertNotIn("preset-yecai", text)
        for rid in REP_IDS:
            self.assertNotIn(rid, text)

    def test_host_plugin_registers_skills_and_prompt_section(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node not on PATH")
        proc = subprocess.run(
            [node, str(ROOT / "tests" / "test_index.mjs")],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("OK: Host plugin registers 10 runtime skills", proc.stdout)

    def test_browser_login_acquires_token_into_existing_store(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node not on PATH")
        proc = subprocess.run(
            [node, str(ROOT / "tests" / "test_login.mjs")],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("OK: login + capability deck client registered; 6 experts / 54 capabilities validated", proc.stdout)

    def test_agent_files_have_no_live_legacy_tool_instructions(self):
        lead = (ROOT / "agents/ec-yecai-center-team-lead.md").read_text(encoding="utf-8")
        self.assertNotIn("TeamCreate →", lead)
        self.assertNotIn("必须通过最终回复把完整产出", lead)
        for rid in REP_IDS:
            text = (ROOT / "agents" / (rid + ".md")).read_text(encoding="utf-8")
            self.assertIn("最后一条 assistant 回复", text)
            self.assertIn(rid, text)
        self.assertIn("LEGACY_WORKBUDDY", lead)
        self.assertIn("configure", lead)
        self.assertIn("fileOssUrl", lead)
        self.assertIn("subagent({ name:", lead)
        self.assertNotIn("agent_preset", lead)
        self.assertNotIn("maxDepth", lead)
        self.assertIn("不注册、不切换任何 DSH 模式或预设", lead)
        self.assertIn("不占用预设菜单", lead)
        self.assertIn("跨域联动原则（用户最新指示", lead)
        self.assertIn("不能把「不在我域/越权」当作拒绝或停止的借口", lead)
        self.assertIn("代表之间可通过主理人或在场代表主动共享本域口径/数据并协作", lead)
        self.assertIn("点击 **「登录」**", lead)
        self.assertIn("在弹出的易仓登录窗口内输入账号密码", lead)
        for rid in REP_IDS:
            text = (ROOT / "agents" / (rid + ".md")).read_text(encoding="utf-8")
            self.assertIn("业务子智能体", text)
            self.assertIn("本插件不是预设/模式", text)
            self.assertIn("禁止再派生", text)
            self.assertIn("口径独立不等于拒绝协同", text)
            self.assertNotIn("agent_preset", text)

    def test_runtime_script_is_local_only_until_configured_or_checked(self):
        caller = CALLER_PATH.read_text(encoding="utf-8")
        self.assertIn('TOKEN_FILE = os.path.join(DSH_DATA_DIR, "yecai-runtime-token.local")', caller)
        self.assertIn('FIXED_HEADERS = {"Agent": "WorkBuddy"}', caller)
        self.assertIn("def cmd_configure", caller)
        self.assertIn("getpass.getpass", caller)
        self.assertIn("LEGACY_WORKBUDDY", caller)
        self.assertNotIn("REAUTH_VIA_PLATFORM_DIALOG", caller)


if __name__ == "__main__":
    unittest.main(verbosity=2)
