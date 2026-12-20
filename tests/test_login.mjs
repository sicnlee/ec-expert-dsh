// Offline tests for the browser-login token acquisition port. No real browser is launched,
// no password is collected, and no Eccang network request is made.
import assert from 'node:assert/strict'
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { readFileSync as readText } from 'node:fs'
import vm from 'node:vm'

import { chromeCandidates, findChrome, profileDir, startBrowserLogin, LOGIN_URL } from '../login/browser-login.js'
import { clearStoredToken, dshHome, parseTokenKv, readStoredToken, storeDir, tokenExpiry, tokenFilePath, writeStoredToken } from '../login/token-store.js'
import { createLoginController, createLoginHandlers, LOGIN_BASE_PATH } from '../login/routes.js'

function b64url(value) {
  return Buffer.from(JSON.stringify(value)).toString('base64url')
}
function fakeJwt(expSeconds, marker = 'offline-login-test') {
  return `${b64url({ alg: 'none', typ: 'JWT' })}.${b64url({ exp: expSeconds, marker })}.offline-not-a-real-signature`
}
function deferred() {
  let resolve, reject
  const promise = new Promise((res, rej) => { resolve = res; reject = rej })
  return { promise, resolve, reject }
}
const flush = () => new Promise(resolve => setImmediate(resolve))

const temp = mkdtempSync(join(tmpdir(), 'ec-yecai-login-test-'))
const env = { DSH_HOME: temp }
const oldDataDir = process.env.YECAI_DSH_DATA_DIR
process.env.YECAI_DSH_DATA_DIR = join(temp, 'yecai-center')

try {
  // ---- Token KV store shared with yecai_secure_call.py ----
  assert.equal(dshHome(env), temp)
  assert.equal(storeDir(env), join(temp, 'yecai-center'))
  assert.equal(profileDir(env), join(temp, 'yecai-center', 'chrome-profile'))
  assert.equal(tokenFilePath(env), join(temp, 'yecai-center', 'yecai-runtime-token.local'))
  assert.deepEqual(parseTokenKv('A=1\n# comment\nB=x=y\n\n'), { A: '1', B: 'x=y' })

  const future = Math.floor(Date.now() / 1000) + 3600
  const token = fakeJwt(future)
  mkdirSync(join(temp, 'yecai-center'), { recursive: true })
  // Pre-existing operator-specific keys survive, while a new login never inherits old company/user.
  writeFileSync(tokenFilePath(env), 'CUSTOM_KEY=keep\nX_ACCESS_TOKEN=old\nCOMPANY_CODE=OLD\nUSER_ID=OLD_USER\n', 'utf8')
  const saved = writeStoredToken({ token: `Bearer ${token}`, companyCode: 'new-co' }, env)
  assert.equal(saved.tokenLength, token.length)
  let stored = readStoredToken(env)
  assert.equal(stored.token, token)
  assert.equal(stored.companyCode, 'new-co')
  assert.equal(stored.userId, undefined)
  let disk = readFileSync(tokenFilePath(env), 'utf8')
  assert.ok(disk.includes(`X_ACCESS_TOKEN=${token}`))
  assert.match(disk, /X_PROJECT_TOKEN_V2=/)
  assert.match(disk, /CUSTOM_KEY=keep/)
  assert.match(disk, /USER_ID=\n/)
  assert.equal(tokenExpiry(token), future * 1000)
  const token2 = fakeJwt(future + 20, 'second-user')
  writeStoredToken({ token: token2 }, env)
  stored = readStoredToken(env)
  assert.equal(stored.token, token2)
  assert.equal(stored.companyCode, undefined, 'old companyCode must not carry over to another login')
  assert.equal(tokenExpiry('not-a-jwt'), null)
  assert.equal(tokenExpiry(fakeJwt(Math.floor(Date.now() / 1000) - 60)) < Date.now(), true)
  assert.throws(() => writeStoredToken({ token: 'short' }, env), /无效/)
  clearStoredToken(env)
  assert.equal(readStoredToken(env), undefined)

  // ---- Browser discovery (no real browser started) ----
  const winEnv = {
    PROGRAMFILES: 'C:\\Program Files', 'PROGRAMFILES(X86)': 'C:\\Program Files (x86)',
    LOCALAPPDATA: 'C:\\Users\\tester\\AppData\\Local',
  }
  const candidates = chromeCandidates({ platform: 'win32', env: winEnv })
  assert.ok(candidates.some(p => p.endsWith('Google\\Chrome\\Application\\chrome.exe')))
  assert.ok(candidates.some(p => p.endsWith('Microsoft\\Edge\\Application\\msedge.exe')), 'Edge fallback must exist')
  const edge = candidates.find(p => p.endsWith('msedge.exe'))
  assert.equal(findChrome({ platform: 'win32', env: winEnv, exists: p => p === edge }), edge)
  assert.equal(findChrome({ platform: 'win32', env: winEnv, exists: () => false }), undefined)
  const overrideCandidates = chromeCandidates({ platform: 'win32', env: { ...winEnv, DSH_CHROME_PATH: 'Z:\\Portable\\chrome.exe' } })
  assert.equal(overrideCandidates[0], 'Z:\\Portable\\chrome.exe')
  assert.ok(LOGIN_URL.startsWith('https://home.eccang.com/login?'))
  assert.equal(typeof startBrowserLogin, 'function')
  assert.equal(typeof WebSocket, 'function', 'Node must provide built-in WebSocket for CDP')

  // ---- Controller: start -> pending -> token acquired -> KV file -> signedIn ----
  const fixedNow = Date.now()
  const loginToken = fakeJwt(Math.floor(fixedNow / 1000) + 3600, 'controller')
  let decision = deferred()
  let closes = 0
  let diagnostics = 0
  let startOptions
  const makeFakeSession = () => ({
    result: decision.promise,
    close: async () => { closes += 1; decision.reject(new Error('登录已取消')) },
    diagnose: async () => {
      diagnostics += 1
      return { pageUrl: 'https://home.eccang.com/login?redirectPath=x', inputCount: 2, hasTokenKey: false, storageKeyCount: 3 }
    },
  })
  clearStoredToken(env)
  const controller = createLoginController({
    findChrome: () => 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe',
    startBrowserLogin: (options) => { startOptions = options; return makeFakeSession() },
    now: () => fixedNow,
    makeWriteKey: () => 'w'.repeat(64),
    timeoutMs: 1234, pollIntervalMs: 56,
  })
  const started = await controller.start()
  assert.equal(started.status, 200)
  assert.equal(started.body.state, 'started')
  assert.equal(startOptions.timeoutMs, 1234)
  assert.equal(startOptions.pollIntervalMs, 56)
  let status = await controller.status()
  assert.equal(status.autoPending, true)
  assert.match(status.autoHint, /输入易仓账号密码/)
  assert.equal(status.writeKey, 'w'.repeat(64))
  assert.equal(status.signedIn, false)
  assert.equal(JSON.stringify(status).includes(loginToken), false)
  assert.equal(diagnostics >= 1, true)

  decision.resolve({ token: loginToken, companyCode: 'ntcompany' })
  await flush()
  status = await controller.status()
  assert.equal(status.autoPending, false)
  assert.equal(status.signedIn, true)
  assert.equal(status.expired, false)
  assert.equal(status.companyCode, 'ntcompany')
  assert.equal(status.lastSuccessAt, fixedNow)
  assert.equal(status.expiresAt, Math.floor(fixedNow / 1000 + 3600) * 1000)
  assert.equal(readStoredToken(env).token, loginToken)
  assert.equal(JSON.stringify(status).includes(loginToken), false, 'status must never echo the token')

  // Logout clears only the DSH token and reports signed out.
  const logout = await controller.logout()
  assert.equal(logout.signedIn, false)
  assert.equal((await controller.status()).signedIn, false)

  // ---- Cancel is immediate, idempotent-ish through the controller, and does not write ----
  decision = deferred()
  const cancelController = createLoginController({
    findChrome: () => 'C:\\Chrome.exe',
    startBrowserLogin: () => makeFakeSession(),
    writeStoredToken: () => { throw new Error('must not save a cancelled login') },
    readStoredToken: () => undefined,
    makeWriteKey: () => 'k'.repeat(64),
  })
  assert.equal((await cancelController.start()).status, 200)
  await cancelController.cancel()
  assert.equal(closes, 1)
  let cancelledStatus = await cancelController.status()
  assert.equal(cancelledStatus.autoPending, false)
  assert.equal(cancelledStatus.signedIn, false)
  await cancelController.cancel()
  assert.equal(closes, 1, 'cancel must be idempotent')

  // ---- Errors are surfaced; no token is written ----
  decision = deferred()
  let writeAttempts = 0
  const failing = createLoginController({
    findChrome: () => 'C:\\Chrome.exe',
    startBrowserLogin: () => makeFakeSession(),
    writeStoredToken: () => { writeAttempts += 1 },
    readStoredToken: () => undefined,
    makeWriteKey: () => 'e'.repeat(64),
  })
  await failing.start()
  decision.reject(new Error('登录等待超时（5 分钟）。请重新点「登录」。'))
  await flush()
  let failedStatus = await failing.status()
  assert.equal(failedStatus.autoPending, false)
  assert.match(failedStatus.lastError, /登录等待超时/)
  assert.equal(writeAttempts, 0)

  // ---- No browser: explain and expose the existing terminal configure fallback ----
  const noBrowser = createLoginController({ findChrome: () => undefined, readStoredToken: () => undefined, makeWriteKey: () => 'n'.repeat(64) })
  const unsupported = await noBrowser.start()
  assert.equal(unsupported.status, 503)
  assert.equal(unsupported.body.state, 'unsupported')
  const noBrowserStatus = await noBrowser.status()
  assert.equal(noBrowserStatus.chromeAvailable, false)
  assert.match(noBrowserStatus.fallbackCommand, /yecai_secure_call\.py" configure$/)

  // ---- HTTP handlers: authenticated Peer is enforced by webServer; handler adds method/host/write-key checks ----
  function makeResponse() {
    return {
      statusCode: 0, headers: {}, body: '',
      setHeader(name, value) { this.headers[name.toLowerCase()] = value },
      end(chunk) { this.body = typeof chunk === 'string' ? chunk : String(chunk ?? '') },
      json() { return JSON.parse(this.body) },
    }
  }
  decision = deferred()
  const handlerController = createLoginController({
    findChrome: () => 'C:\\Chrome.exe',
    startBrowserLogin: () => makeFakeSession(),
    writeStoredToken: () => { writeAttempts += 1 },
    readStoredToken: () => ({ token: loginToken, companyCode: 'co', tokenLength: loginToken.length }),
    now: () => fixedNow,
    makeWriteKey: () => 'h'.repeat(64),
  })
  const handlers = createLoginHandlers(handlerController)
  let res = makeResponse()
  await handlers.status({ method: 'GET', headers: { host: '127.0.0.1:19761' } }, res)
  assert.equal(res.statusCode, 200)
  assert.equal(res.headers['cache-control'], 'no-store')
  assert.equal(res.json().writeKey, 'h'.repeat(64))
  assert.equal(res.body.includes(loginToken), false)

  res = makeResponse()
  await handlers.status({ method: 'GET', headers: { host: 'evil.example:19761' } }, res)
  assert.equal(res.statusCode, 403)
  res = makeResponse()
  await handlers.auto({ method: 'POST', headers: { host: '127.0.0.1:19761', 'x-yecai-login-key': 'wrong' } }, res)
  assert.equal(res.statusCode, 403)
  res = makeResponse()
  await handlers.auto({ method: 'GET', headers: { host: '127.0.0.1:19761', 'x-yecai-login-key': 'h'.repeat(64) } }, res)
  assert.equal(res.statusCode, 405)
  assert.equal(res.headers.allow, 'POST')
  res = makeResponse()
  await handlers.auto({ method: 'POST', headers: { host: '127.0.0.1:19761', 'x-yecai-login-key': 'h'.repeat(64) } }, res)
  assert.equal(res.statusCode, 200)
  assert.equal(res.json().state, 'started')
  decision.resolve({ token: loginToken, companyCode: 'co' })
  await flush()
  res = makeResponse()
  await handlers.cancel({ method: 'POST', headers: { host: 'localhost:19761', 'x-yecai-login-key': 'h'.repeat(64) } }, res)
  assert.equal(res.statusCode, 200)
  await handlerController.dispose()

  // ---- Client half: valid module-loading wrapper, keyed slot, login controls source contract ----
  const clientCode = readText(new URL('../client.js', import.meta.url), 'utf8')
  let loaded
  vm.runInNewContext(clientCode, { window: { __ModuleLoader__: { load(value) { loaded = value } } } })
  assert.equal(loaded.id, '@eccang/dsh-yecai-center-expert')
  const fakeReact = {
    createElement() { return null },
    useState() { return [] }, useEffect() {}, useRef() { return {} }, useCallback(fn) { return fn },
  }
  const clientPlugin = loaded.factory((name) => { assert.equal(name, 'react'); return fakeReact })
  assert.deepEqual(Array.from(clientPlugin.inject), ['slots'])
  const registrations = []
  clientPlugin.apply({
    slots: {
      inject(name, create) { return create() },
      register(definition, component) { registrations.push({ definition, component }); return () => {} },
    },
  })
  const loginRegistration = registrations.find(r => r.definition.name === 'plugins.bundle.config')
  const deckRegistration = registrations.find(r => r.definition.name === 'conversation.input.left')
  assert.equal(loginRegistration.definition.key, '@eccang/dsh-yecai-center-expert')
  assert.equal(typeof loginRegistration.component, 'function')
  assert.equal(deckRegistration.definition.id, 'yecai-expert-deck')
  assert.equal(deckRegistration.definition.order, 10)
  assert.equal(typeof deckRegistration.component, 'function')
  for (const expected of ['登录', '重新登录', '取消登录', '退出登录', 'x-yecai-login-key', LOGIN_BASE_PATH]) {
    assert.ok(clientCode.includes(expected), `client missing ${expected}`)
  }

  // Capability deck: the classmate's look/interaction, remapped to this plugin's six domains.
  const catalog = Array.from(clientPlugin.capabilityCatalog)
  assert.deepEqual(catalog.map(e => e.id), ['stock', 'profit', 'settlement', 'amazon', 'kingdee', 'sales'])
  assert.deepEqual(catalog.map(e => e.label), ['库存罗盘', '多平台利润', '结算利润', '亚马逊利润', '金蝶云星空', '全球销售'])
  assert.equal(catalog.length, 6)
  assert.equal(catalog.every(e => e.status === 'ready'), true)
  assert.equal(catalog.every(e => Array.isArray(e.limits) && e.limits.length > 0 && e.summary.length > 10), true)
  const allDomainIds = new Set()
  let totalDomains = 0
  for (const expert of catalog) {
    assert.ok(expert.domains.length >= 4)
    for (const domain of expert.domains) {
      assert.ok(!allDomainIds.has(domain.id), `duplicate domain id ${domain.id}`)
      allDomainIds.add(domain.id)
      assert.ok(domain.label && domain.capability && domain.icon && domain.tone)
      assert.ok(Array.isArray(domain.examples) && domain.examples.length >= 1)
      totalDomains += 1
    }
  }
  assert.equal(totalDomains, 54)
  assert.equal(catalog.find(e => e.id === 'amazon').domains.length, 8)
  const kingdeeLedgers = ['kdPurchaseIn', 'kdSalesOut', 'kdSalesReturn', 'kdFirstOut', 'kdFirstIn', 'kdOtherOut', 'kdOtherIn', 'kdAssembly', 'kdStdReceivable', 'kdFeeReceivable']
  assert.equal(catalog.find(e => e.id === 'kingdee').domains.filter(d => kingdeeLedgers.includes(d.id)).length, 10, '10 Kingdee inventory-detail tabs')
  assert.ok(catalog.find(e => e.id === 'profit').domains.some(d => d.id === 'mppOffline' && d.label === '线下费用'))
  for (const expected of [
    'EXPERT TEAM · 插件已启用', '专家 · ${domainCount} 能力', '选择一位专家查看功能，或直接用日常说法提问。',
    '答不了', 'yecai-deck-examples', 'yecai-deck-toggle', 'yecai-deck-card',
    'conversation.input.left', 'useDocumentPortal', '复制这句', '收起面板',
  ]) {
    assert.ok(clientCode.includes(expected), `capability deck missing ${expected}`)
  }

  console.log('OK: login + capability deck client registered; 6 experts / 54 capabilities validated')
} finally {
  if (oldDataDir === undefined) delete process.env.YECAI_DSH_DATA_DIR
  else process.env.YECAI_DSH_DATA_DIR = oldDataDir
  rmSync(temp, { recursive: true, force: true })
}
