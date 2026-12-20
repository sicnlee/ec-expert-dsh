// Offline test for the Host entry. Run: node tests/test_index.mjs
import assert from 'node:assert/strict'
import { existsSync, statSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const root = dirname(dirname(fileURLToPath(import.meta.url)))
const mod = await import(pathToFileURL(join(root, 'index.js')).href)

assert.deepEqual(mod.inject, ['skills', 'systemPrompt'])
assert.equal(typeof mod.apply, 'function')
assert.equal(mod.default, undefined, 'Host plugin must use the named apply export form only')
assert.equal(mod.BUNDLED_SKILL_NAMES.length, 10)
assert.equal(mod.PROMPT_SECTION_NAME, 'plugin:yecai-expert-team')

const skills = mod.loadBundledSkills(root)
assert.deepEqual(skills.map(s => s.name), [...mod.BUNDLED_SKILL_NAMES])
for (const skill of skills) {
  assert.equal(skill.source, 'runtime')
  assert.deepEqual(skill.invocation, { modelInvocable: true, userInvocable: true })
  assert.ok(skill.description && skill.description.length > 5)
  assert.ok(skill.content.length > 100)
  assert.ok(!skill.content.startsWith('---'), `${skill.name}: frontmatter should be removed from content`)
  assert.ok(skill.path.endsWith(join('skills', skill.name, 'SKILL.md')))
  assert.ok(existsSync(skill.path))
  assert.equal(skill.resourceBase.kind, 'directory')
  assert.equal(skill.resourceBase.path, join(root, 'skills', skill.name))
  assert.ok(statSync(join(skill.resourceBase.path, 'SKILL.md')).isFile())
}
const routing = skills.find(s => s.name === 'yecai-routing')
for (const expected of ['dsh-runtime-adapter.md', 'DSH 插件运行适配', '不是代理模式/预设', 'ec-yecai-center-team-lead.md']) {
  assert.ok(routing.content.includes(expected), `routing skill missing ${expected}`)
}
for (const expected of ['<!-- DSH-RUNTIME-ADAPTER-v1 -->', '~/.dsh/yecai-center/yecai-runtime-token.local']) {
  assert.ok(routing.content.includes(expected))
}

const registered = []
const removed = []
const sections = []
const disposers = []
const injected = []
const routes = []
const removedRoutes = []
const fakeCtx = {
  effect(fn) {
    const dispose = fn()
    assert.equal(typeof dispose, 'function')
    disposers.push(dispose)
    return dispose
  },
  skills: {
    register(skill) {
      assert.equal(typeof skill, 'object')
      assert.equal(skill.provider, undefined, 'registry must assign the runtime provider')
      registered.push(skill)
      return () => { removed.push(skill.name) }
    },
  },
  systemPrompt: {
    section(definition) {
      sections.push(definition)
      return () => { sections.splice(sections.indexOf(definition), 1) }
    },
  },
  inject(names, callback) {
    injected.push([...names])
    const webDisposers = []
    callback({
      effect(fn) {
        const dispose = fn()
        assert.equal(typeof dispose, 'function')
        webDisposers.push(dispose)
        return dispose
      },
      webServer: {
        register(route) {
          routes.push(route)
          return () => { removedRoutes.push(route.path) }
        },
      },
    })
    disposers.push(...webDisposers)
  },
}

mod.apply(fakeCtx, {})
assert.deepEqual(registered.map(s => s.name), [...mod.BUNDLED_SKILL_NAMES])
assert.equal(sections.length, 1)
const note = sections[0]
assert.equal(note.name, 'plugin:yecai-expert-team')
assert.equal(note.order, 880)
assert.equal(note.interpolate, false)
for (const expected of [
  '不是代理模式', '不需要也请不要切换模式或预设',
  'yecai-routing', 'ec-yecai-center-team-lead.md', 'read', 'subagent',
  '<skill_dir>/../../agents/ec-yecai-center-team-lead.md',
  '子代理例外', '禁止再派生', '普通编码或无关任务',
]) {
  assert.ok(note.text.includes(expected), `prompt section missing ${expected}`)
}
assert.ok(!note.text.includes('agent_preset'), 'prompt should not mention a preset-selection parameter')

assert.deepEqual(injected, [['webServer']], 'web login backend should be optional via ctx.inject')
assert.deepEqual(routes.map(r => r.path).sort(), [
  '/plugins/yecai-expert-team/login/auto',
  '/plugins/yecai-expert-team/login/cancel',
  '/plugins/yecai-expert-team/login/logout',
  '/plugins/yecai-expert-team/login/status',
])
for (const route of routes) {
  assert.equal(route.kind, 'exact')
  assert.equal(route.auth, 'required')
  assert.equal(typeof route.handler, 'function')
}

assert.equal(disposers.length, 16, '10 skills + 1 prompt + 4 routes + 1 login-controller cleanup')
for (const dispose of disposers.reverse()) dispose()
assert.deepEqual(removed, [...mod.BUNDLED_SKILL_NAMES].reverse())
assert.equal(sections.length, 0, 'prompt section should be removed by its disposer')
assert.equal(removedRoutes.length, 4, 'login routes should be removed by their disposers')

// Malformed/renamed frontmatter must fail loud rather than silently misregister.
assert.throws(() => mod.parseSkillFrontmatter('no front matter', 'bad.md'), /missing YAML frontmatter/)
assert.throws(() => mod.parseSkillFrontmatter('---\nname: Bad_Name\ndescription: "x"\n---\nbody', 'bad.md'), /invalid or missing skill name/)
assert.throws(() => mod.parseSkillFrontmatter('---\nname: good-name\ndescription: ""\n---\nbody', 'bad.md'), /missing skill description/)
const parsed = mod.parseSkillFrontmatter('---\nname: good-name\ndescription: "a \\"quoted\\" description"\n---\n\nbody line\n')
assert.equal(parsed.name, 'good-name')
assert.equal(parsed.description, 'a "quoted" description')
assert.equal(parsed.content, 'body line\n')

console.log('OK: Host plugin registers 10 runtime skills + 1 conditional prompt section and disposes them')
