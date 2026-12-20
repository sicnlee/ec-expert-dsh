// Login acquisition routes, adapted from the classmate plugin's login routes.
// Scope: only obtain and persist the Eccang token. Business functions remain in
// the existing skills/tools and read the same KV file as before.
import { randomBytes, timingSafeEqual } from 'node:crypto'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { findChrome, startBrowserLogin } from './browser-login.js'
import { clearStoredToken, readStoredToken, tokenExpiry, writeStoredToken } from './token-store.js'

export const LOGIN_BASE_PATH = '/plugins/yecai-expert-team/login'
export const WRITE_KEY_HEADER = 'x-yecai-login-key'
export const DEFAULT_LOGIN_TIMEOUT_MS = 5 * 60 * 1000
export const DEFAULT_LOGIN_POLL_MS = 1_500

function messageOf(error) {
  return error instanceof Error ? error.message : String(error)
}

function loopbackHost(rawHost) {
  const host = Array.isArray(rawHost) ? rawHost[0] : rawHost
  if (typeof host !== 'string') return true
  const trimmed = host.trim().toLowerCase()
  if (trimmed === '') return true
  let hostname
  if (trimmed.startsWith('[')) {
    const end = trimmed.indexOf(']')
    hostname = end >= 0 ? trimmed.slice(0, end + 1) : trimmed
  } else {
    hostname = trimmed.split(':')[0]
  }
  return ['127.0.0.1', 'localhost', '[::1]', '::1'].includes(hostname)
}

function safeEqual(a, b) {
  if (typeof a !== 'string' || typeof b !== 'string') return false
  const left = Buffer.from(a, 'utf8')
  const right = Buffer.from(b, 'utf8')
  return left.length === right.length && timingSafeEqual(left, right)
}

function sendJson(res, status, body) {
  res.statusCode = status
  res.setHeader('content-type', 'application/json; charset=utf-8')
  res.setHeader('cache-control', 'no-store')
  res.end(JSON.stringify(body))
}

function fallbackCommandFor(root) {
  const script = join(root, 'skills', 'yecai-routing', 'scripts', 'yecai_secure_call.py')
  return `python -X utf8 "${script}" configure`
}

/**
 * Owns the current browser-login operation and derived status. No token is
 * returned by status; the acquired token goes only into the existing KV file.
 */
export function createLoginController(options = {}) {
  const root = options.pluginRoot ?? dirname(dirname(fileURLToPath(import.meta.url)))
  const findBrowser = options.findChrome ?? findChrome
  const startLogin = options.startBrowserLogin ?? startBrowserLogin
  const writeToken = options.writeStoredToken ?? writeStoredToken
  const readToken = options.readStoredToken ?? (() => readStoredToken())
  const clearToken = options.clearStoredToken ?? (() => clearStoredToken())
  const now = options.now ?? (() => Date.now())
  const makeKey = options.makeWriteKey ?? (() => randomBytes(32).toString('hex'))
  const timeoutMs = options.timeoutMs ?? DEFAULT_LOGIN_TIMEOUT_MS
  const pollIntervalMs = options.pollIntervalMs ?? DEFAULT_LOGIN_POLL_MS
  const writeKey = makeKey()

  let active
  let lastError
  let lastSuccessAt

  const cancel = async () => {
    const session = active
    active = undefined
    if (session !== undefined) {
      try { await session.close() } catch { /* idempotent cleanup */ }
    }
  }

  const start = async () => {
    await cancel()
    lastError = undefined
    let chrome
    try {
      chrome = findBrowser()
    } catch (error) {
      lastError = messageOf(error)
      return { status: 503, body: { state: 'unsupported', reason: lastError } }
    }
    if (chrome === undefined) {
      lastError = '未找到 Chrome / Chromium / Edge。可在终端运行 configure 备用方式，或设置 DSH_CHROME_PATH 后重试。'
      return { status: 503, body: { state: 'unsupported', reason: lastError } }
    }

    let session
    try {
      session = startLogin({ timeoutMs, pollIntervalMs })
    } catch (error) {
      lastError = messageOf(error)
      return { status: 500, body: { state: 'error', reason: lastError } }
    }
    active = session

    // The background completion writes exactly the file consumed by
    // yecai_secure_call.py. A stale superseded/cancelled session never writes.
    session.result.then((result) => {
      if (active !== session) return
      try {
        writeToken(result)
        lastSuccessAt = now()
        lastError = undefined
      } catch (error) {
        lastError = `登录成功但保存凭证失败：${messageOf(error)}`
      } finally {
        active = undefined
      }
    }, (error) => {
      if (active !== session) return
      lastError = messageOf(error)
      active = undefined
    })

    return {
      status: 200,
      body: { state: 'started', method: 'browser', message: '已打开易仓登录窗口。请在该窗口登录；本插件会自动获取令牌。' },
    }
  }

  const status = async () => {
    const stored = readToken()
    const token = stored?.token ?? ''
    const expiresAt = token ? tokenExpiry(token) : null
    const currentTime = now()
    const expired = expiresAt !== null && expiresAt <= currentTime
    let autoDiag = null
    let autoHint = ''
    if (active !== undefined) {
      try {
        autoDiag = await active.diagnose()
        const page = autoDiag?.pageUrl ?? ''
        if (autoDiag?.hasTokenKey === true) autoHint = '已检测到登录令牌，正在完成保存…'
        else if (page.includes('/login') && autoDiag?.inputCount > 0) autoHint = '登录页已打开，请在弹出的浏览器窗口中输入易仓账号密码。'
        else if (page.includes('/login')) autoHint = '正在打开易仓登录页…'
        else if (page !== '') autoHint = '请在登录窗口中完成登录，成功后本页会自动更新。'
      } catch (error) {
        autoDiag = { pageUrl: '', inputCount: 0, hasTokenKey: false, storageKeyCount: 0, lastError: messageOf(error) }
      }
    }
    let chromeAvailable = false
    try { chromeAvailable = findBrowser() !== undefined } catch { /* treated as unavailable */ }
    return {
      signedIn: token.length > 0,
      expired,
      tokenLength: token.length,
      companyCode: stored?.companyCode ?? null,
      expiresAt,
      remainingMs: expiresAt === null ? null : Math.max(0, expiresAt - currentTime),
      autoPending: active !== undefined,
      autoHint,
      autoDiag,
      chromeAvailable,
      lastError: lastError ?? null,
      lastSuccessAt: lastSuccessAt ?? null,
      writeKey,
      fallbackCommand: fallbackCommandFor(root),
    }
  }

  const logout = async () => {
    await cancel()
    lastError = undefined
    lastSuccessAt = undefined
    clearToken()
    return { state: 'ok', signedIn: false }
  }

  const dispose = async () => {
    await cancel()
  }

  return { writeKey, start, status, cancel, logout, dispose }
}

/** Build plain Node HTTP handlers; exported separately so they are testable without DSH. */
export function createLoginHandlers(controller) {
  const guard = (req, needWrite) => {
    if (!loopbackHost(req.headers?.host)) {
      return { ok: false, status: 403, reason: '只允许回环地址访问' }
    }
    if (needWrite) {
      const raw = req.headers?.[WRITE_KEY_HEADER]
      const supplied = Array.isArray(raw) ? raw[0] : raw
      if (!safeEqual(supplied, controller.writeKey)) {
        return { ok: false, status: 403, reason: '写操作校验失败（请从插件面板重新操作）' }
      }
    }
    return { ok: true }
  }
  const methodNotAllowed = (res, allow) => {
    res.setHeader('allow', allow)
    sendJson(res, 405, { state: 'error', reason: `只接受 ${allow}` })
  }
  return {
    status: async (req, res) => {
      if (req.method !== 'GET') { methodNotAllowed(res, 'GET'); return }
      const check = guard(req, false)
      if (!check.ok) { sendJson(res, check.status, { state: 'rejected', reason: check.reason }); return }
      try {
        sendJson(res, 200, await controller.status())
      } catch (error) {
        sendJson(res, 500, { state: 'error', reason: messageOf(error) })
      }
    },
    auto: async (req, res) => {
      if (req.method !== 'POST') { methodNotAllowed(res, 'POST'); return }
      const check = guard(req, true)
      if (!check.ok) { sendJson(res, check.status, { state: 'rejected', reason: check.reason }); return }
      try {
        const result = await controller.start()
        sendJson(res, result.status, result.body)
      } catch (error) {
        sendJson(res, 500, { state: 'error', reason: messageOf(error) })
      }
    },
    cancel: async (req, res) => {
      if (req.method !== 'POST') { methodNotAllowed(res, 'POST'); return }
      const check = guard(req, true)
      if (!check.ok) { sendJson(res, check.status, { state: 'rejected', reason: check.reason }); return }
      try {
        await controller.cancel()
        sendJson(res, 200, { state: 'ok', message: '已取消登录。' })
      } catch (error) {
        sendJson(res, 500, { state: 'error', reason: messageOf(error) })
      }
    },
    logout: async (req, res) => {
      if (req.method !== 'POST') { methodNotAllowed(res, 'POST'); return }
      const check = guard(req, true)
      if (!check.ok) { sendJson(res, check.status, { state: 'rejected', reason: check.reason }); return }
      try {
        sendJson(res, 200, await controller.logout())
      } catch (error) {
        sendJson(res, 500, { state: 'error', reason: messageOf(error) })
      }
    },
  }
}

/**
 * Register the optional web login UI backend. Every route requires the normal
 * DSH authenticated peer; POSTs additionally require the per-process write key.
 */
export function registerLoginRoutes(webCtx, options = {}) {
  const controller = createLoginController({ ...options, pluginRoot: options.pluginRoot })
  const handlers = createLoginHandlers(controller)
  const add = (suffix, handler) => webCtx.effect(() => webCtx.webServer.register({
    kind: 'exact',
    path: `${LOGIN_BASE_PATH}/${suffix}`,
    auth: 'required',
    handler,
  }))
  add('status', handlers.status)
  add('auto', handlers.auto)
  add('cancel', handlers.cancel)
  add('logout', handlers.logout)
  webCtx.effect(() => () => { void controller.dispose() })
  return controller
}
