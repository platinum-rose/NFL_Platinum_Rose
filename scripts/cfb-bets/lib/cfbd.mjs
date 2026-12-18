/**
 * CollegeFootballData.com client (free tier). Key: CFBD_API_KEY in the repo .env.
 * The key is read here, trimmed (the .env line may end in \r on Windows), sent only in the
 * Authorization header, and never printed, logged, or written to disk.
 */
import fs from 'node:fs';
import path from 'node:path';

const BASE = process.env.CFBD_BASE || 'https://apinext.collegefootballdata.com';

export function readCfbdKey(root = process.cwd()) {
  let v = process.env.CFBD_API_KEY;
  if (!v) {
    const envPath = path.join(root, '.env');
    if (fs.existsSync(envPath)) {
      for (const line of fs.readFileSync(envPath, 'utf8').split(/\r?\n/)) {
        const m = line.match(/^\s*CFBD_API_KEY\s*=\s*(.*)$/);
        if (m) { v = m[1]; break; }
      }
    }
  }
  if (!v) throw new Error('CFBD_API_KEY missing from environment and .env');
  v = v.replace(/\r/g, '').trim().replace(/^["']|["']$/g, '').trim();
  if (!v) throw new Error('CFBD_API_KEY is empty after trimming');
  return v;
}

let callCount = 0;
export const cfbdCalls = () => callCount;

export async function cfbd(endpoint, params = {}, { key = readCfbdKey(), retries = 2 } = {}) {
  const url = new URL(endpoint.replace(/^\/?/, '/'), BASE);
  for (const [k, v] of Object.entries(params)) if (v != null) url.searchParams.set(k, String(v));
  for (let attempt = 0; ; attempt++) {
    callCount++;
    const r = await fetch(url, { headers: { Authorization: `Bearer ${key}`, Accept: 'application/json' }, signal: AbortSignal.timeout(30000) });
    if (r.ok) return r.json();
    // Error text never contains the key; still, report only status + path.
    if ((r.status === 429 || r.status >= 500) && attempt < retries) { await new Promise(s => setTimeout(s, 1500 * (attempt + 1))); continue; }
    throw new Error(`CFBD ${r.status} on ${url.pathname}${url.search}`);
  }
}
