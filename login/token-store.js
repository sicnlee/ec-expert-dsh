// KV storage bridge for the existing Eccang business callers.
// The login UI obtains {token, companyCode} and writes the same user-level file
// yecai_secure_call.py already reads; all business logic stays untouched.
import { chmodSync, mkdirSync, readFileSync, renameSync, unlinkSync, writeFileSync } from 'node:fs'
import { homedir } from 'node:os'
import { join } from 'node:path'

/** DSH home: same resolution order as the bundled Python caller. */
export function dshHome(env = process.env) {
  const configured = env.DSH_HOME
  if (typeof configured === 'string' && configured.trim() !== '') return configured.trim()
  return join(homedir(), '.dsh')
}

/** Plugin-private user-level directory; never inside the plugin/workspace. */
export function storeDir(env = process.env) {
  const override = env.YECAI_DSH_DATA_DIR
  if (typeof override === 'string' && override.trim() !== '') return override.trim()
  return join(dshHome(env), 'yecai-center')
}

export function tokenFilePath(env = process.env) {
  return join(storeDir(env), 'yecai-runtime-token.local')
}

export function profileDir(env = process.env) {
  return join(storeDir(env), 'chrome-profile')
}

/** Parse the line-oriented KV format shared with yecai_secure_call.py. */
export function parseTokenKv(text) {
  const out = {}
  if (typeof text !== 'string') return out
  for (const rawLine of text.replace(/^\uFEFF/, '').split(/\r?\n/)) {
    const line = rawLine.trim()
    if (!line || line.startsWith('#') || !line.includes('=')) continue
    const index = line.indexOf('=')
    const key = line.slice(0, index).trim()
    if (key) out[key] = line.slice(index + 1).trim()
  }
  return out
}

/** Read primary DSH credentials. Never falls back to WorkBuddy here; status mirrors the primary store. */
export function readStoredToken(env = process.env) {
  const file = tokenFilePath(env)
  let cfg
  try {
    cfg = parseTokenKv(readFileSync(file, 'utf8'))
  } catch {
    return undefined
  }
  const token = cfg.X_ACCESS_TOKEN || cfg.X_PROJECT_TOKEN_V2 || ''
  if (!token) return undefined
  return {
    token,
    companyCode: cfg.COMPANY_CODE || undefined,
    userId: cfg.USER_ID || undefined,
    file,
  }
}

/**
 * Save the token obtained by the browser login into the existing DSH KV file.
 * The file is written atomically and owner-only on POSIX. Previous company/user
 * values are NOT carried onto a different login; `userinfo` may backfill them.
 */
export function writeStoredToken(credentials, env = process.env) {
  const token = credentials?.token
  if (typeof token !== 'string') {
    throw new Error('登录页返回的 token 无效')
  }
  const clean = token.trim().replace(/^Bearer\s+/i, '')
  if (clean.length <= 20 || /\s/.test(clean)) {
    throw new Error('登录页返回的 token 无效')
  }
  const companyCode = typeof credentials?.companyCode === 'string' ? credentials.companyCode.trim() : ''
  const userId = typeof credentials?.userId === 'string' ? credentials.userId.trim() : ''
  const dir = storeDir(env)
  mkdirSync(dir, { recursive: true, mode: 0o700 })
  const file = tokenFilePath(env)
  const previous = (() => {
    try { return parseTokenKv(readFileSync(file, 'utf8')) } catch { return {} }
  })()
  // Keep unrelated operator keys if present, but never carry company/user from
  // another token (a new login can be a different Eccang account/company).
  const lines = [
    `X_ACCESS_TOKEN=${clean}`,
    `X_PROJECT_TOKEN_V2=${clean}`,
    `COMPANY_CODE=${companyCode}`,
    `USER_ID=${userId}`,
  ]
  const handled = new Set(['X_ACCESS_TOKEN', 'X_PROJECT_TOKEN_V2', 'COMPANY_CODE', 'USER_ID'])
  for (const [key, value] of Object.entries(previous)) {
    if (!handled.has(key) && key !== 'token' && key !== 'access_token') lines.push(`${key}=${value}`)
  }
  const temp = `${file}.${process.pid}.${Date.now()}.tmp`
  writeFileSync(temp, lines.join('\n') + '\n', { encoding: 'utf8', mode: 0o600 })
  try {
    if (process.platform !== 'win32') chmodSync(temp, 0o600)
    renameSync(temp, file)
    if (process.platform !== 'win32') {
      try { chmodSync(file, 0o600) } catch { /* best effort */ }
    }
  } catch (error) {
    try { writeFileSync(file, lines.join('\n') + '\n', { encoding: 'utf8', mode: 0o600 }) } catch { /* original error below */ }
    try { unlinkSync(temp) } catch { /* ignore */ }
    throw error
  }
  return { file, companyCode: companyCode || undefined, tokenLength: clean.length }
}

/** Delete only the DSH primary token file. Legacy WorkBuddy credentials are untouched. */
export function clearStoredToken(env = process.env) {
  const file = tokenFilePath(env)
  try {
    writeFileSync(file, 'X_ACCESS_TOKEN=\nX_PROJECT_TOKEN_V2=\nCOMPANY_CODE=\nUSER_ID=\n', { encoding: 'utf8', mode: 0o600 })
    if (process.platform !== 'win32') {
      try { chmodSync(file, 0o600) } catch { /* best effort */ }
    }
  } catch {
    // Missing file already means signed out.
  }
}

/** JWT exp in epoch milliseconds; null if unavailable (same policy as the Python caller: exp is optional). */
export function tokenExpiry(token) {
  try {
    const parts = String(token).split('.')
    if (parts.length < 2) return null
    const padded = parts[1].replace(/-/g, '+').replace(/_/g, '/') + '='.repeat((4 - (parts[1].length % 4)) % 4)
    const payload = JSON.parse(Buffer.from(padded, 'base64').toString('utf8'))
    const exp = payload?.exp
    if (typeof exp !== 'number' || !Number.isFinite(exp)) return null
    return exp > 1e11 ? exp : exp * 1000
  } catch {
    return null
  }
}
