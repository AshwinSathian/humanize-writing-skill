// Runs tools/ship.mjs against a pretend wrangler and a local site, so nothing real is touched.
import test from 'node:test'
import assert from 'node:assert/strict'
import { execFileSync, spawn, spawnSync } from 'node:child_process'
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

// A checkout on an unmerged branch with an unsaved edit. The pretend npm, npx and node write down which commit's files they ran on.
function shipCopy(mode) {
  const dir = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), 'ship-'))), work = path.join(dir, 'work'), log = path.join(dir, 'log')
  const env = Object.fromEntries(Object.entries(process.env).filter(([k]) => !k.startsWith('GIT_')))
  const git = (...args) => execFileSync('git', ['-c', 'user.name=t', '-c', 'user.email=t@example.com', ...args], { cwd: work, env, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] })
  for (const d of ['work/site/tools', 'bin']) fs.mkdirSync(path.join(dir, d), { recursive: true })
  for (const cmd of ['npm', 'npx', 'node']) {
    fs.writeFileSync(path.join(dir, 'bin', cmd), `#!/bin/bash\necho "${cmd} $* on $(cat which)" >> "${log}"\n[ "$MODE" != failing ] || [ "$*" != "test" ]\n`)
    fs.chmodSync(path.join(dir, 'bin', cmd), 0o755)
  }
  fs.copyFileSync(path.resolve('tools/ship.sh'), path.join(work, 'site/tools/ship.sh'))
  fs.writeFileSync(path.join(work, 'site/which'), 'main')
  git('init', '-b', 'main')
  git('add', '-A')
  git('commit', '-m', 'main')
  git('remote', 'add', 'origin', work)
  git('checkout', '-b', 'wip')
  git('commit', '--allow-empty', '-m', 'unmerged')
  fs.writeFileSync(path.join(work, 'site/which'), 'unsaved')
  const { status, stdout } = spawnSync('bash', ['site/tools/ship.sh'], { cwd: work, encoding: 'utf8', env: { ...env, MODE: mode, PATH: path.join(dir, 'bin') + path.delimiter + env.PATH } })
  const ran = fs.readFileSync(log, 'utf8').trim().split('\n'), copies = git('worktree', 'list').trim().split('\n').length - 1
  fs.rmSync(dir, { recursive: true })
  return { status, stdout, ran, copies }
}
test('origin/main ships, not the branch or the unsaved edit here, and the note names both', () => {
  const { status, stdout, ran, copies } = shipCopy('good')
  assert.equal(status, 0)
  assert.deepEqual(ran.filter((l) => !l.endsWith(' on main')), [])
  assert.match(ran.join('\n'), /^npm ci on[^]*^node .*ship\.mjs/m)
  assert.match(stdout, /M .*which\n\w+ unmerged/)
  assert.equal(copies, 0)
})
test('nothing ships when a check fails, and the copy is still removed', () => {
  const { status, ran, copies } = shipCopy('failing')
  assert.deepEqual([status, ran.filter((l) => /ship\.mjs/.test(l)), copies], [1, [], 0])
})
