// Runs tools/ship.mjs against a pretend wrangler and a local site, so nothing real is touched.
import test from 'node:test'
import assert from 'node:assert/strict'
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import fs from 'node:fs'
import { createServer } from 'node:http'
import os from 'node:os'
import path from 'node:path'

const SHIP = path.resolve('tools/ship.mjs')

// Copies dist/ to a folder named after the branch, unless told to misbehave there.
const FAKE = `#!/usr/bin/env node
const fs = require('node:fs'), branch = process.argv.at(-1)
fs.appendFileSync('calls', branch + '\\n')
if (process.env.MODE !== branch) fs.cpSync('dist', branch, { recursive: true })
`

async function ship(mode) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ship-'))
  fs.mkdirSync(path.join(dir, 'dist'))
  fs.mkdirSync(path.join(dir, 'bin'))
  fs.writeFileSync(path.join(dir, 'bin/npx'), FAKE, { mode: 0o755 })
  const site = createServer((req, res) => {
    const file = path.join(dir, req.url.split('?')[0])
    if (file.endsWith('build.txt')) res.writeHead(fs.existsSync(file) ? 200 : 404).end(fs.existsSync(file) ? fs.readFileSync(file) : '')
    else res.writeHead(200).end('A page')
  }).listen(0, '127.0.0.1')
  await once(site, 'listening')
  const at = `http://127.0.0.1:${site.address().port}`
  const env = { ...process.env, MODE: mode, SHIP_WAIT: '0', SHIP_PREVIEW: `${at}/check`, SHIP_SITE: `${at}/main`, PATH: path.join(dir, 'bin') + path.delimiter + process.env.PATH }
  const [code] = await once(spawn(process.execPath, [SHIP], { cwd: dir, env, stdio: 'ignore' }), 'exit')
  site.close()
  const branches = fs.readFileSync(path.join(dir, 'calls'), 'utf8').trim().split('\n')
  fs.rmSync(dir, { recursive: true })
  return { code, branches }
}

test('ship: a good build goes to the preview, then live', async () => assert.deepEqual(await ship('good'), { code: 0, branches: ['check', 'main'] }))
test('ship: a build that fails on the preview never goes live', async () => assert.deepEqual(await ship('check'), { code: 1, branches: ['check'] }))
test('ship: a live site that does not change is an error', async () => assert.deepEqual(await ship('main'), { code: 1, branches: ['check', 'main'] }))
