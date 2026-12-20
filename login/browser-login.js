// Adapted from dsh-plugin-finance-experts/src/browser-login.ts (author: yangtaiwei).
// Login acquisition only: a plugin-owned browser, the user enters credentials there,
// and the plugin reads the resulting token from the page's own localStorage via CDP.
import { spawn, spawnSync } from 'node:child_process'
import { existsSync, mkdirSync } from 'node:fs'
import { profileDir } from './token-store.js'

/** Eccang user-center login page (same page and redirect used by the classmate plugin). */
export const LOGIN_URL = 'https://home.eccang.com/login?redirectPath=%2Fentry%2FEMX71D%2FERP%2Fprofit_system'

/** Environment overrides for a portable / non-default browser installation. */
export const CHROME_PATH_ENV = ['DSH_CHROME_PATH', 'CHROME_PATH']

function envValue(env, name) {
  const raw = env[name]
  if (raw === undefined) return undefined
  const trimmed = raw.trim()
  return trimmed.length === 0 ? undefined : trimmed
}

/** Browser executable candidates, in priority order. Injectable inputs make this unit-testable. */
export function chromeCandidates(options = {}) {
  const platform = options.platform ?? process.platform
  const env = options.env ?? process.env
  const out = []
  for (const name of CHROME_PATH_ENV) {
    const value = envValue(env, name)
    if (value !== undefined) out.push(value)
  }
  if (platform === 'win32') {
    const pf = envValue(env, 'PROGRAMFILES') ?? 'C:\\Program Files'
    const pf86 = envValue(env, 'PROGRAMFILES(X86)') ?? envValue(env, 'PROGRAMFILES(x86)') ?? 'C:\\Program Files (x86)'
    const local = envValue(env, 'LOCALAPPDATA') ?? 'C:\\Users\\%USERNAME%\\AppData\\Local'
    out.push(
      `${pf}\\Google\\Chrome\\Application\\chrome.exe`,
      `${pf86}\\Google\\Chrome\\Application\\chrome.exe`,
      `${local}\\Google\\Chrome\\Application\\chrome.exe`,
      `${pf}\\Microsoft\\Edge\\Application\\msedge.exe`,
      `${pf86}\\Microsoft\\Edge\\Application\\msedge.exe`,
      `${local}\\Microsoft\\Edge\\Application\\msedge.exe`,
      `${local}\\Chromium\\Application\\chrome.exe`,
    )
    return out
  }
  if (platform === 'darwin') {
    out.push(
      '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
      '/Applications/Chromium.app/Contents/MacOS/Chromium',
      '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    )
    return out
  }
  out.push(
    '/usr/bin/google-chrome',
    '/usr/bin/google-chrome-stable',
    '/usr/bin/chromium',
    '/usr/bin/chromium-browser',
    '/snap/bin/chromium',
  )
  return out
}

/** Find an installed Chrome / Chromium / Edge. */
export function findChrome(options = {}) {
  const exists = options.exists ?? existsSync
  return chromeCandidates(options).find((candidate) => exists(candidate))
}

export { profileDir }

function sleep(ms, signal) {
  return new Promise((resolve, reject) => {
    if (signal?.aborted === true) {
      reject(new Error('已取消'))
      return
    }
    const timer = setTimeout(() => {
      signal?.removeEventListener('abort', onAbort)
      resolve()
    }, ms)
    const onAbort = () => {
      clearTimeout(timer)
      reject(new Error('已取消'))
    }
    signal?.addEventListener('abort', onAbort, { once: true })
  })
}

/** Minimal Chrome DevTools Protocol client over Node's built-in WebSocket. */
class CdpClient {
  constructor(ws) {
    this.ws = ws
    this.nextId = 0
    this.pending = new Map()
    ws.onmessage = (event) => {
      try {
        const msg = JSON.parse(String(event.data))
        if (typeof msg.id === 'number') {
          const resolve = this.pending.get(msg.id)
          if (resolve !== undefined) {
            this.pending.delete(msg.id)
            resolve(msg)
          }
        }
      } catch {
        // Ignore non-JSON frames.
      }
    }
  }

  static async connect(wsUrl) {
    const ws = new WebSocket(wsUrl)
    await new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(new Error('CDP 连接超时')), 5_000)
      ws.onopen = () => {
        clearTimeout(timer)
        resolve()
      }
      ws.onerror = () => {
        clearTimeout(timer)
        reject(new Error('CDP 连接失败'))
      }
    })
    return new CdpClient(ws)
  }

  async send(method, params = {}) {
    const id = ++this.nextId
    return await new Promise((resolve, reject) => {
      const timer = setTimeout(() => {
        this.pending.delete(id)
        reject(new Error(`CDP ${method} 超时`))
      }, 8_000)
      this.pending.set(id, (msg) => {
        clearTimeout(timer)
        resolve(msg)
      })
      this.ws.send(JSON.stringify({ id, method, params }))
    })
  }

  async evaluate(expression) {
    const msg = await this.send('Runtime.evaluate', {
      expression,
      returnByValue: true,
      awaitPromise: true,
    })
    const result = msg.result
    return result?.result?.value
  }

  close() {
    try {
      this.ws.close()
    } catch {
      // Ignore.
    }
  }
}

async function waitForCdp(port, deadline) {
  while (Date.now() < deadline) {
    try {
      const res = await fetch(`http://127.0.0.1:${String(port)}/json/version`, {
        signal: AbortSignal.timeout(1_000),
      })
      if (res.ok) return true
    } catch {
      // Browser not ready yet.
    }
    await sleep(300)
  }
  return false
}

async function findTarget(port) {
  try {
    const res = await fetch(`http://127.0.0.1:${String(port)}/json/list`, {
      signal: AbortSignal.timeout(2_000),
    })
    const list = await res.json()
    return (
      list.find((t) => t.type === 'page' && t.url.includes('eccang.com') && t.webSocketDebuggerUrl !== undefined) ??
      list.find((t) => t.type === 'page' && t.webSocketDebuggerUrl !== undefined)
    )
  } catch {
    return undefined
  }
}

const DIAG_EXPRESSION = `(function(){
  return JSON.stringify({
    pageUrl: location.href,
    inputCount: document.querySelectorAll('input').length,
    hasTokenKey: !!localStorage.getItem('pro__Access-Token'),
    storageKeyCount: Object.keys(localStorage).length
  });
})()`

// Fixed read-only expression. It never accepts caller-supplied JS and only reads
// the login page's own token + public company-info fields.
const TOKEN_EXPRESSION = `(function(){
  var t = localStorage.getItem('pro__Access-Token');
  if (!t) return '';
  try { var p = JSON.parse(t); if (p && typeof p === 'object' && 'value' in p) t = p.value; } catch (e) {}
  var c = '';
  try {
    var u = JSON.parse(localStorage.getItem('pro__uesr_info') || 'null');
    if (u && typeof u === 'object' && 'value' in u) u = u.value;
    if (u && typeof u === 'object') c = u.subjectCodeEncrypt || u.companyCode || '';
  } catch (e) {}
  return JSON.stringify({ token: typeof t === 'string' ? t : '', companyCode: c });
})()`

/**
 * Start the plugin-owned browser login. The returned Promise resolves only after
 * a non-empty token is read from the logged-in page; it never reads passwords.
 */
export function startBrowserLogin(options = {}) {
  const timeoutMs = options.timeoutMs ?? 5 * 60 * 1000
  const pollIntervalMs = options.pollIntervalMs ?? 1_500
  const controller = new AbortController()
  const fetchImpl = options.fetch ?? fetch
  const spawnImpl = options.spawn ?? spawn
  const findBrowser = options.findChrome ?? findChrome

  let child
  let client
  let closed = false
  let rejectOnCancel
  let lastDiag
  let lastError
  let activePort

  const cleanup = async (reason = 'cancel') => {
    if (closed) return
    closed = true
    controller.abort()
    if (reason === 'cancel') rejectOnCancel?.(new Error('登录已取消'))
    rejectOnCancel = undefined
    client?.close()
    client = undefined
    if (child !== undefined) {
      const pid = child.pid
      if (pid !== undefined && process.platform === 'win32') {
        try {
          spawnSync('taskkill', ['/pid', String(pid), '/T', '/F'], { stdio: 'ignore', windowsHide: true })
        } catch {
          // Fall through to child.kill.
        }
      } else if (pid !== undefined) {
        try {
          process.kill(-pid, 'SIGTERM')
        } catch {
          // Fall through to child.kill.
        }
      }
      try {
        child.kill('SIGTERM')
      } catch {
        // Ignore.
      }
      child = undefined
    }
  }

  const jsonFetch = async (url) => {
    const res = await fetchImpl(url, { signal: AbortSignal.timeout(2_000) })
    return res
  }

  const findPageTarget = async (port) => {
    try {
      const res = await jsonFetch(`http://127.0.0.1:${String(port)}/json/list`)
      const list = await res.json()
      return (
        list.find((t) => t.type === 'page' && t.url.includes('eccang.com') && t.webSocketDebuggerUrl !== undefined) ??
        list.find((t) => t.type === 'page' && t.webSocketDebuggerUrl !== undefined)
      )
    } catch {
      return undefined
    }
  }

  const parseDiag = (raw) => {
    if (typeof raw !== 'string' || raw.length === 0) return undefined
    const d = JSON.parse(raw)
    return {
      pageUrl: typeof d.pageUrl === 'string' ? d.pageUrl : '',
      inputCount: typeof d.inputCount === 'number' ? d.inputCount : 0,
      hasTokenKey: d.hasTokenKey === true,
      storageKeyCount: typeof d.storageKeyCount === 'number' ? d.storageKeyCount : 0,
    }
  }

  const run = (async () => {
    const chrome = findBrowser()
    if (chrome === undefined) {
      throw new Error(
        '未找到 Chrome / Chromium / Edge。登录需要本机装有其中之一（Windows 自带 Edge 即可，macOS 装 Chrome 或 Edge）。' +
          '浏览器不在默认位置时，可设环境变量 DSH_CHROME_PATH 指向它；也可以改用终端 configure 备用方式。',
      )
    }

    const dir = profileDir()
    mkdirSync(dir, { recursive: true, mode: 0o700 })
    const port = 20_000 + Math.floor(Math.random() * 20_000)
    activePort = port

    child = spawnImpl(
      chrome,
      [
        `--remote-debugging-port=${String(port)}`,
        `--user-data-dir=${dir}`,
        '--no-first-run',
        '--no-default-browser-check',
        '--disable-features=Translate,MediaRouter',
        LOGIN_URL,
      ],
      { detached: true, stdio: 'ignore', windowsHide: true },
    )
    child.unref?.()

    const deadline = Date.now() + timeoutMs
    // Wait until either Chrome's debugger is ready or the caller cancelled.
    let ready = false
    const readyDeadline = Math.min(deadline, Date.now() + 20_000)
    while (Date.now() < readyDeadline) {
      if (controller.signal.aborted) throw new Error('登录已取消')
      try {
        const res = await fetchImpl(`http://127.0.0.1:${String(port)}/json/version`, {
          signal: AbortSignal.timeout(1_000),
        })
        if (res.ok) {
          ready = true
          break
        }
      } catch {
        // Not ready yet.
      }
      await sleep(300, controller.signal)
    }
    if (!ready) throw new Error('Chrome 启动了但调试端口没就绪。请检查是否有安全软件拦截。')

    let companyCode
    while (Date.now() < deadline) {
      if (controller.signal.aborted) throw new Error('登录已取消')

      if (client === undefined) {
        const target = await findPageTarget(port)
        if (target?.webSocketDebuggerUrl !== undefined) {
          try {
            client = await CdpClient.connect(target.webSocketDebuggerUrl)
          } catch {
            client = undefined
          }
        }
      }

      if (client !== undefined) {
        try {
          try {
            const parsedDiag = parseDiag(await client.evaluate(DIAG_EXPRESSION))
            if (parsedDiag !== undefined) lastDiag = parsedDiag
          } catch {
            // Diagnostics must never break the main login flow.
          }

          const raw = await client.evaluate(TOKEN_EXPRESSION)
          if (typeof raw === 'string' && raw.length > 0) {
            const parsed = JSON.parse(raw)
            const token = typeof parsed.token === 'string' ? parsed.token : ''
            if (token.length > 20) {
              if (typeof parsed.companyCode === 'string' && parsed.companyCode.length > 0) {
                companyCode = parsed.companyCode
              }
              await cleanup('done')
              return { token, ...(companyCode === undefined ? {} : { companyCode }) }
            }
          }
        } catch (error) {
          lastError = error instanceof Error ? error.message : String(error)
          // Page navigation can invalidate the CDP target; reconnect next poll.
          client.close()
          client = undefined
        }
      }

      await sleep(pollIntervalMs, controller.signal)
    }

    await cleanup('done')
    throw new Error('登录等待超时（5 分钟）。请重新点「登录」。')
  })()

  const cancelled = new Promise((_resolve, reject) => {
    rejectOnCancel = reject
  })
  const result = Promise.race([run, cancelled])
  // Consumers still receive real errors; this avoids unhandled warnings on cancel/timeout.
  result.catch(() => {})

  const diagnose = async () => {
    if (lastDiag !== undefined) {
      return { ...lastDiag, ...(lastError === undefined ? {} : { lastError }) }
    }
    if (activePort !== undefined) {
      const target = await findPageTarget(activePort)
      if (target?.webSocketDebuggerUrl !== undefined) {
        try {
          const probe = await CdpClient.connect(target.webSocketDebuggerUrl)
          try {
            const parsed = parseDiag(await probe.evaluate(DIAG_EXPRESSION))
            if (parsed !== undefined) return { ...parsed, ...(lastError === undefined ? {} : { lastError }) }
          } finally {
            probe.close()
          }
        } catch (error) {
          lastError = error instanceof Error ? error.message : String(error)
        }
      }
    }
    return {
      pageUrl: '',
      inputCount: 0,
      hasTokenKey: false,
      storageKeyCount: 0,
      ...(lastError === undefined ? {} : { lastError }),
    }
  }

  return { result, close: () => cleanup('cancel'), diagnose }
}
