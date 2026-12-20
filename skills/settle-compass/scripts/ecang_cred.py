#!/usr/bin/env python3
"""易仓结算利润（mpf）凭据管理器 —— DSH 版，读「专家团统一凭据文件」。

本脚本与 yecai_secure_call.py 共用 DSH 用户级**同一个凭据文件**，不再维护独立副本：
    主路径  ~/.dsh/yecai-center/yecai-runtime-token.local（KV 格式，团队安全脚本同源）
    兼容    ~/.workbuddy/yecai-runtime-token.local       （旧 WorkBuddy，只读回退）
    兼容    ~/.eccang/credentials.json               （旧 JSON，只读回退）

    团队文件格式（KV，一行一个）：
        X_ACCESS_TOKEN=<JWT>
        X_PROJECT_TOKEN_V2=<同一 JWT>
        COMPANY_CODE=<公司编码>
        USER_ID=<可选>

    这样做的原因：两套凭据曾长期并存，团队文件是 rbs（新），旧文件是 bth（10 月快照），
    脚本误读旧文件会连到错误的公司或直接过期，且报错像「token 失效」极难定位。

    - 不在专家包内，不会被打包分发，也不会进 git
    - 环境变量 ECCANG_CRED_FILE 可覆盖路径（测试用）
    - 明文存放。只在本机使用，不要同步到云盘或聊天工具

用法：
    # 查状态（默认动作）—— 只读，不写任何文件
    python -X utf8 ecang_cred.py --status
    python -X utf8 ecang_cred.py --status --json

    # token 过期后换新：直接写团队 KV 文件（保留 USER_ID）
    python -X utf8 ecang_cred.py --set --from-clipboard --company rbs
    python -X utf8 ecang_cred.py --set --from-stdin
    python -X utf8 ecang_cred.py --set --token eyJ...        # 会进命令历史，不推荐

    # 清除：只清旧 JSON 回退文件，**不删团队文件**（团队凭据由 yecai-routing 管理）
    python -X utf8 ecang_cred.py --clear

退出码：
    0  保存成功 / token 当前有效
    1  失败（读写文件出错等）
    2  参数错误
    3  token 缺失 / 已过期 / 解析失败 —— 需要重新粘贴

作为库使用：
    from ecang_cred import resolve, TokenError
    token, company, source, info = resolve()
"""

import argparse
import base64
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime

RC_OK = 0
RC_FAIL = 1
RC_ARG = 2
RC_TOKEN = 3

DEFAULT_COMPANY_HINT = "bth"

# 一段合法 JWT 的三段式特征（eyJ 开头是 {" 的 base64url）
JWT_RE = re.compile(r"eyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}")


class TokenError(Exception):
    """token 不可用：缺失、过期或格式不合法。调用方应映射为退出码 3。"""

    def __init__(self, message, hint=None):
        super().__init__(message)
        self.message = message
        self.hint = hint


def _utf8():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass


# ---------------------------------------------------------------- 路径与文件

# 专家团统一凭据（KV 格式，与 skills/yecai-routing/scripts/yecai_secure_call.py 同源）
_DSH_HOME = os.environ.get("DSH_HOME") or os.path.join(os.path.expanduser("~"), ".dsh")
_DSH_DATA_DIR = os.environ.get("YECAI_DSH_DATA_DIR") or os.path.join(_DSH_HOME, "yecai-center")
TEAM_TOKEN_FILE = os.path.join(_DSH_DATA_DIR, "yecai-runtime-token.local")
# 旧 WorkBuddy 凭据：只读兼容，不修改旧目录。
WORKBUDDY_TOKEN_FILE = os.path.join(os.path.expanduser("~"), ".workbuddy", "yecai-runtime-token.local")
# 旧独立凭据（JSON），仅作只读回退
LEGACY_CRED_FILE = os.path.join(os.path.expanduser("~"), ".eccang", "credentials.json")

KV_TOKEN_KEYS = ("X_ACCESS_TOKEN", "X_PROJECT_TOKEN_V2", "token")
KV_COMPANY_KEYS = ("COMPANY_CODE", "COMPANY", "company")
KV_USER_KEYS = ("USER_ID", "USERID", "userId")


def cred_path():
    """当前生效的凭据文件：默认团队 KV 文件，ECCANG_CRED_FILE 可覆盖。"""
    override = os.environ.get("ECCANG_CRED_FILE", "").strip()
    if override:
        return os.path.abspath(os.path.expanduser(override))
    return TEAM_TOKEN_FILE


def legacy_cred_path():
    return LEGACY_CRED_FILE


def is_team_file(path=None):
    return os.path.normcase(os.path.abspath(path or cred_path())) == os.path.normcase(
        os.path.abspath(TEAM_TOKEN_FILE)
    )


def _parse_kv(text):
    """解析团队 KV 格式；返回 dict 或 None（不像 KV 时）。"""
    data = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        data[key.strip()] = value.strip()
    if not data:
        return None
    token = ""
    for key in KV_TOKEN_KEYS:
        if data.get(key):
            token = data[key]
            break
    if not token:
        return None
    company = ""
    for key in KV_COMPANY_KEYS:
        if data.get(key):
            company = data[key]
            break
    user_id = ""
    for key in KV_USER_KEYS:
        if data.get(key):
            user_id = data[key]
            break
    return {"token": token, "company": company, "userId": user_id, "_format": "kv", "_raw": data}


def _load_file(path):
    """读单个凭据文件，自动识别 KV / JSON；不存在或无效返回 None。"""
    if not path or not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8-sig") as fh:
            text = fh.read()
    except OSError as exc:
        print("警告：凭据文件读取失败（%s），按无凭据处理：%s" % (path, exc), file=sys.stderr)
        return None

    stripped = text.lstrip()
    if stripped.startswith("{"):
        try:
            data = json.loads(text)
        except json.JSONDecodeError as exc:
            print("警告：凭据文件 JSON 解析失败（%s）：%s" % (path, exc), file=sys.stderr)
            return None
        if isinstance(data, dict) and data.get("token"):
            data["_format"] = "json"
            return data
        return None

    kv = _parse_kv(text)
    if kv:
        kv["_path"] = path
    return kv


def load():
    """读取凭据：团队 KV 文件优先，其次旧 JSON 回退。

    返回 dict（至少含 token），无可用凭据返回 None。
    """
    team = _load_file(TEAM_TOKEN_FILE)
    if team:
        team["_path"] = TEAM_TOKEN_FILE
        team["_source_file"] = "团队统一凭据"
        return team
    legacy_team = _load_file(WORKBUDDY_TOKEN_FILE)
    if legacy_team:
        legacy_team["_path"] = WORKBUDDY_TOKEN_FILE
        legacy_team["_source_file"] = "旧 WorkBuddy 团队凭据（只读兼容）"
        print(
            "提示：正在只读兼容旧 WorkBuddy 凭据 %s。"
            "建议在 DSH 中运行 yecai_secure_call.py configure 写入 %s。" % (
                WORKBUDDY_TOKEN_FILE, TEAM_TOKEN_FILE
            ),
            file=sys.stderr,
        )
        return legacy_team
    legacy = _load_file(LEGACY_CRED_FILE)
    if legacy:
        legacy["_path"] = LEGACY_CRED_FILE
        legacy["_source_file"] = "旧独立凭据（已弃用，建议改用团队文件）"
        print(
            "提示：正在使用旧凭据 %s。团队统一凭据 %s 不存在，"
            "建议运行 yecai-routing 的 check 重新写入。" % (LEGACY_CRED_FILE, TEAM_TOKEN_FILE),
            file=sys.stderr,
        )
        return legacy
    return None


def _write_private(path, payload):
    """写 JSON 凭据文件（旧格式 / ECCANG_CRED_FILE 覆盖场景），权限收紧到仅本人可读。"""
    directory = os.path.dirname(path)
    if directory and not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=2)
    os.replace(tmp, path)
    if sys.platform != "win32":
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass


def _write_team_kv(path, token, company, user_id=""):
    """按团队 KV 格式写凭据，保留文件里其它键（如 USER_ID、未来新增字段）。

    团队安全脚本 yecai_secure_call.py 读的就是这个格式，所以写入必须保持 KV，
    绝不能在这里落 JSON —— 否则团队侧会读不到 token，表现为「凭据突然失效」。
    """
    existing = {}
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8-sig") as fh:
                for line in fh:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, _, v = line.partition("=")
                        existing[k.strip()] = v.strip()
        except OSError:
            existing = {}

    if not user_id:
        for key in KV_USER_KEYS:
            if existing.get(key):
                user_id = existing[key]
                break

    lines = [
        "X_ACCESS_TOKEN=%s" % token,
        "X_PROJECT_TOKEN_V2=%s" % token,
        "COMPANY_CODE=%s" % company,
        "USER_ID=%s" % user_id,
    ]
    skip = set(KV_TOKEN_KEYS) | set(KV_COMPANY_KEYS) | set(KV_USER_KEYS)
    for key, value in existing.items():
        if key not in skip:
            lines.append("%s=%s" % (key, value))

    directory = os.path.dirname(path)
    if directory and not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    os.replace(tmp, path)
    if sys.platform != "win32":
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass


# ---------------------------------------------------------------- token 处理


def clean_token(raw):
    """把用户可能粘进来的各种形态洗成裸 JWT。

    容忍：Bearer 前缀、包裹引号、换行与空格、整段请求头、curl 命令、
          devtools 复制的 "authorization: eyJ..."。
    """
    text = (raw or "").strip()
    if not text:
        return ""

    # 先看整体是不是就是裸 token
    compact = "".join(text.split())
    if JWT_RE.fullmatch(compact):
        return compact

    # 否则在文本里找第一段像 JWT 的东西
    match = JWT_RE.search(text)
    if match:
        return match.group(0)

    # 兜底：去引号与 Bearer 前缀后返回，交给 decode 去判定合法性
    cleaned = text.strip().strip('"').strip("'").strip()
    if cleaned.lower().startswith("bearer "):
        cleaned = cleaned[7:].strip()
    return "".join(cleaned.split())


def _b64url_decode(segment):
    pad = "=" * (-len(segment) % 4)
    return base64.urlsafe_b64decode(segment + pad)


def decode_jwt(token):
    """解析 JWT payload（不验签，只取 exp / account / 签发时间）。

    返回 dict，至少包含 exp；解析失败抛 TokenError。
    """
    parts = token.split(".")
    if len(parts) != 3:
        raise TokenError(
            "token 格式不对：JWT 应该是三段用点分隔，实际 %d 段" % len(parts),
            hint="确认复制的是 authorization 请求头里 eyJ 开头的那一整串，不要带上 'Bearer ' 以外的东西",
        )
    try:
        payload = json.loads(_b64url_decode(parts[1]).decode("utf-8"))
    except Exception as exc:  # noqa: BLE001
        raise TokenError("token 载荷无法解析：%s" % exc, hint="可能复制时被截断了，请重新完整复制")

    if not isinstance(payload, dict):
        raise TokenError("token 载荷不是 JSON 对象")

    exp = payload.get("exp")
    try:
        exp = int(exp)
    except (TypeError, ValueError):
        raise TokenError("token 里没有可用的 exp 字段，无法判断有效期")

    info = {
        "exp": exp,
        "account": payload.get("account") or "",
        "raw_payload_keys": sorted(payload.keys()),
    }
    iat = payload.get("iat")
    if iat is None and payload.get("currentTimeMillis"):
        try:
            iat = int(payload["currentTimeMillis"]) // 1000
        except (TypeError, ValueError):
            iat = None
    if iat:
        try:
            info["iat"] = int(iat)
        except (TypeError, ValueError):
            pass
    return info


def _fmt_ts(ts):
    try:
        return datetime.fromtimestamp(int(ts)).strftime("%Y-%m-%d %H:%M:%S")
    except Exception:  # noqa: BLE001
        return "?"


def _fmt_duration(seconds):
    seconds = int(seconds)
    if seconds < 0:
        seconds = -seconds
        prefix = "已过期 "
    else:
        prefix = "剩余 "
    if seconds < 60:
        return prefix + "%d 秒" % seconds
    if seconds < 3600:
        return prefix + "%.1f 分钟" % (seconds / 60)
    if seconds < 86400:
        return prefix + "%.1f 小时" % (seconds / 3600)
    return prefix + "%.1f 天" % (seconds / 86400)


# ---------------------------------------------------------------- 对外解析


def resolve(token=None, company=None, allow_expired=False):
    """按优先级解析出可用的 (token, company, source, jwt_info)。

    优先级：显式参数 > 环境变量 > 凭据文件。

    抛 TokenError 表示需要用户重新粘贴；其余异常表示环境问题。
    """
    env_token = os.environ.get("ECCANG_TOKEN", "")
    env_company = os.environ.get("ECCANG_COMPANY", "")
    cred = load() or {}

    if token:
        raw, source = token, "命令行参数"
    elif env_token:
        raw, source = env_token, "环境变量 ECCANG_TOKEN"
    elif cred.get("token"):
        raw, source = cred["token"], "凭据文件 %s" % cred_path()
    else:
        raise TokenError(
            "没有可用的 token（命令行、环境变量、凭据文件都没有）",
            hint="复制 token 后运行：python -X utf8 ecang_cred.py --set --from-clipboard --company %s" % (
                company or env_company or DEFAULT_COMPANY_HINT
            ),
        )

    tok = clean_token(raw)
    info = decode_jwt(tok)

    now = int(time.time())
    expired = now >= info["exp"]
    if expired and not allow_expired:
        raise TokenError(
            "token 已过期（%s 过期，%s）" % (_fmt_ts(info["exp"]), _fmt_duration(info["exp"] - now)),
            hint="重新复制 token 后运行：python -X utf8 ecang_cred.py --set --from-clipboard",
        )

    co = (company or env_company or cred.get("company") or "").strip()
    if not co:
        raise TokenError(
            "缺少公司编码 company",
            hint="运行命令时加 --company <编码>，或在 --set 时一并保存",
        )

    return tok, co, source, info


def describe(cred=None):
    """把凭据状态渲染成人类可读的多行文本。"""
    if cred is None:
        cred = load()
    path = (cred or {}).get("_path") or cred_path()
    lines = ["凭据文件：%s" % path]
    if cred and cred.get("_source_file"):
        lines.append("来源：%s（%s 格式）" % (cred["_source_file"], cred.get("_format", "?")))
    if cred is None:
        lines.append("状态：**无凭据**（团队文件与旧文件都不存在或无效）")
        lines.append("")
        lines.append("团队统一凭据应由 yecai-routing 的 check 写入：%s" % TEAM_TOKEN_FILE)
        lines.append("如需手工写入（会覆盖团队文件）：")
        lines.append("  python -X utf8 ecang_cred.py --set --from-clipboard --company <公司编码>")
        return lines

    tok = clean_token(cred.get("token", ""))
    lines.append("状态：凭据已存")
    lines.append("公司编码：%s" % (cred.get("company") or "（未保存）"))
    try:
        info = decode_jwt(tok)
    except TokenError as exc:
        lines.append("token：**不可用** —— %s" % exc.message)
        return lines

    now = int(time.time())
    # 只对旧 JSON 文件回写 iat/exp；团队 KV 文件保持只读，避免破坏团队侧格式
    if not is_team_file(path):
        changed = False
        if info.get("iat") and cred.get("iat") != info["iat"]:
            cred["iat"] = info["iat"]
            changed = True
        if cred.get("exp") != info["exp"]:
            cred["exp"] = info["exp"]
            changed = True
        if changed:
            try:
                payload = {k: v for k, v in cred.items() if not k.startswith("_")}
                _write_private(path, payload)
            except OSError:
                pass

    lines.append("账号：%s" % (info.get("account") or "（token 内无 account）"))
    if info.get("iat"):
        lines.append("签发：%s" % _fmt_ts(info["iat"]))
    lines.append("过期：%s" % _fmt_ts(info["exp"]))
    remain = info["exp"] - now
    if remain <= 0:
        lines.append("状态：**已过期**（%s）" % _fmt_duration(remain))
        lines.append("")
        lines.append("处理：重新复制 token，然后")
        lines.append("  python -X utf8 ecang_cred.py --set --from-clipboard")
    else:
        lines.append("有效期：%s" % _fmt_duration(remain))
        if remain < 2 * 3600:
            lines.append("提示：剩余不足 2 小时，建议现在换新 token，避免跑到一半失效")
    return lines


# ---------------------------------------------------------------- 读取来源


def _read_clipboard():
    """读系统剪贴板。失败抛 TokenError（提示改用 --from-stdin）。"""
    try:
        if sys.platform == "win32":
            proc = subprocess.run(
                ["powershell", "-NoProfile", "-NonInteractive", "-Command", "Get-Clipboard -Raw"],
                capture_output=True, timeout=25,
            )
            text = proc.stdout.decode("utf-8", errors="replace")
            if proc.returncode != 0:
                raise RuntimeError(proc.stderr.decode("utf-8", errors="replace")[:200])
            return text
        if sys.platform == "darwin":
            proc = subprocess.run(["pbpaste"], capture_output=True, timeout=15)
            return proc.stdout.decode("utf-8", errors="replace")
        for cmd in (["xclip", "-selection", "clipboard", "-o"], ["xsel", "--clipboard", "--output"]):
            try:
                proc = subprocess.run(cmd, capture_output=True, timeout=10)
                if proc.returncode == 0:
                    return proc.stdout.decode("utf-8", errors="replace")
            except FileNotFoundError:
                continue
        raise RuntimeError("找不到可用的剪贴板工具（xclip / xsel）")
    except Exception as exc:  # noqa: BLE001
        raise TokenError(
            "读剪贴板失败：%s" % exc,
            hint="改用交互输入：python -X utf8 ecang_cred.py --set --from-stdin",
        )


def _read_stdin():
    print("粘贴 token 后回车（输入不回显）：", end="", file=sys.stderr, flush=True)
    try:
        import getpass

        return getpass.getpass("")
    except Exception:  # noqa: BLE001
        return sys.stdin.readline()


# ---------------------------------------------------------------- CLI


def _do_set(args):
    if args.token:
        raw, src = args.token, "命令行参数"
    elif args.from_clipboard:
        raw, src = _read_clipboard(), "剪贴板"
    elif args.from_stdin:
        raw, src = _read_stdin(), "交互输入"
    else:
        print("参数错误：--set 需要配合 --from-clipboard / --from-stdin / --token 之一", file=sys.stderr)
        return RC_ARG

    raw = (raw or "").strip()
    if not raw:
        print("失败：%s里没有内容" % src, file=sys.stderr)
        return RC_TOKEN

    tok = clean_token(raw)
    if not tok:
        print("失败：没从%s里识别出 token" % src, file=sys.stderr)
        return RC_TOKEN

    try:
        info = decode_jwt(tok)
    except TokenError as exc:
        print("失败：%s" % exc.message, file=sys.stderr)
        if exc.hint:
            print("  %s" % exc.hint, file=sys.stderr)
        preview = raw.replace("\n", " ")[:80]
        print("  %s内容开头：%s" % (src, preview), file=sys.stderr)
        return RC_TOKEN

    now = int(time.time())
    if now >= info["exp"]:
        print("失败：这串 token 已经过期了（%s 过期，%s）" % (
            _fmt_ts(info["exp"]), _fmt_duration(info["exp"] - now)), file=sys.stderr)
        print("  请到 https://home.eccang.com 重新取一串最新的", file=sys.stderr)
        return RC_TOKEN

    old = load() or {}
    company = (args.company or old.get("company") or os.environ.get("ECCANG_COMPANY") or "").strip()
    if not company:
        print("参数错误：首次保存需要指定公司编码，例如 --company %s" % DEFAULT_COMPANY_HINT, file=sys.stderr)
        return RC_ARG

    payload = {
        "company": company,
        "token": tok,
        "account": info.get("account") or "",
        "exp": info["exp"],
        "iat": info.get("iat"),
        "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "source": src,
    }
    target = cred_path()
    try:
        if is_team_file(target):
            _write_team_kv(target, tok, company)
        else:
            _write_private(target, payload)
    except OSError as exc:
        print("失败：写凭据文件出错：%s" % exc, file=sys.stderr)
        return RC_FAIL

    print("已保存到 %s" % target)
    if is_team_file(target):
        print("  格式：团队 KV（X_ACCESS_TOKEN / X_PROJECT_TOKEN_V2 / COMPANY_CODE）")
        print("  说明：与 yecai-routing 安全脚本同源，全团共用这一份凭据")
    print("  账号：%s" % (payload["account"] or "?"))
    print("  公司：%s" % company)
    print("  有效至：%s（%s）" % (_fmt_ts(info["exp"]), _fmt_duration(info["exp"] - now)))
    if info.get("iat") and info["exp"] - info["iat"] > 86400 * 3:
        print("  注意：这串 token 寿命超过 3 天，可能不是页面会话 token，确认一下来源")
    return RC_OK


def _do_clear():
    """只清旧 JSON 回退文件。团队统一凭据不在此清除（由 yecai-routing 管理）。"""
    path = cred_path()
    if is_team_file(path):
        legacy = legacy_cred_path()
        if os.path.exists(legacy):
            try:
                os.remove(legacy)
                print("已删除旧凭据 %s" % legacy)
            except OSError as exc:
                print("失败：删除出错：%s" % exc, file=sys.stderr)
                return RC_FAIL
        else:
            print("旧凭据文件不存在，无需清除")
        print("团队统一凭据 %s **未被删除**。" % TEAM_TOKEN_FILE)
        print("如需更换，用 --set 覆盖，或运行 yecai-routing 的 check 重新写入。")
        return RC_OK

    if not os.path.exists(path):
        print("没有凭据文件，无需清除")
        return RC_OK
    try:
        os.remove(path)
    except OSError as exc:
        print("失败：删除出错：%s" % exc, file=sys.stderr)
        return RC_FAIL
    print("已删除 %s" % path)
    return RC_OK


def main():
    _utf8()

    ap = argparse.ArgumentParser(
        description="易仓 ERP 凭据管理（mpf 通道通用，手工粘贴 token）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="不传动作参数时等同于 --status",
    )
    ap.add_argument("--set", action="store_true", help="保存 token")
    ap.add_argument("--status", action="store_true", help="查看凭据状态（默认动作）")
    ap.add_argument("--clear", action="store_true", help="删除凭据文件")
    ap.add_argument("--from-clipboard", action="store_true", help="从系统剪贴板读取 token")
    ap.add_argument("--from-stdin", action="store_true", help="交互输入 token（不回显）")
    ap.add_argument("--token", help="直接传 token（会进命令历史，不推荐长期使用）")
    ap.add_argument("--company", help="公司编码，如 bth；首次保存必填")
    ap.add_argument("--json", action="store_true", help="以 JSON 输出状态")
    args = ap.parse_args()

    actions = [a for a in (args.set, args.status, args.clear) if a]
    if len(actions) > 1:
        print("参数错误：--set / --status / --clear 只能选一个", file=sys.stderr)
        return RC_ARG
    if not actions:
        args.status = True

    if args.set:
        return _do_set(args)
    if args.clear:
        return _do_clear()

    cred = load()
    if args.json:
        out = {"cred_file": cred_path(), "exists": bool(cred)}
        if cred:
            out["company"] = cred.get("company")
            out["account"] = cred.get("account")
            out["saved_at"] = cred.get("saved_at")
            try:
                info = decode_jwt(clean_token(cred.get("token", "")))
                now = int(time.time())
                out["exp"] = info["exp"]
                out["exp_text"] = _fmt_ts(info["exp"])
                out["remain_seconds"] = info["exp"] - now
                out["valid"] = info["exp"] > now
            except TokenError as exc:
                out["valid"] = False
                out["reason"] = exc.message
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print("\n".join(describe(cred)))

    if not cred:
        return RC_TOKEN
    try:
        resolve(allow_expired=False)
    except TokenError:
        return RC_TOKEN
    return RC_OK


if __name__ == "__main__":
    raise SystemExit(main())
