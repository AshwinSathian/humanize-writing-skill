// Runs tools/ship.mjs against a pretend wrangler and a local site, so nothing real is touched.
import test from 'node:test'
import assert from 'node:assert/strict'
import { execFileSync, spawn } from 'node:child_process'
import { once } from 'node:events'
import fs from 'node:fs'
import { createServer } from 'node:http'
import os from 'node:os'
import path from 'node:path'
import { setTimeout as sleep } from 'node:timers/promises'

const SHIP = path.resolve('tools/ship.mjs')

// Copies dist/ to a folder named after the branch, unless told to misbehave there.
const FAKE = `#!/usr/bin/env node
const fs = require('node:fs'), branch = process.argv.at(-1)
fs.appendFileSync('calls', branch + '\\n')
// Tells the test to send its signals now. A signal from a terminal reaches the whole process group, so this must lead one of its own (signal 0 only asks).
if (process.env.MODE === 'signalled ' + branch) { process.kill(-process.pid, 0); fs.writeFileSync('ready', ''); Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 500) }
if (process.env.MODE === 'refused ' + branch) process.exit(1)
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
  const run = spawn(process.execPath, [SHIP], { cwd: dir, env, stdio: ['ignore', 'ignore', 'pipe'] })
  let said = ''
  run.stderr.on('data', (d) => (said += d))
  const ended = once(run, 'close')
  if (mode.startsWith('signalled')) {
    while (!fs.existsSync(path.join(dir, 'ready')) && run.exitCode === null) await sleep(20)
    for (const s of ['SIGTERM', 'SIGINT', 'SIGHUP']) run.kill(s)
  }
  const [code] = await ended
  site.close()
  const branches = fs.readFileSync(path.join(dir, 'calls'), 'utf8').trim().split('\n')
  fs.rmSync(dir, { recursive: true })
  return { code, branches, says: said.match(/Do not go back|To go back/)?.[0] }
}

test('ship: a good build goes to the preview, then live', async () => assert.deepEqual(await ship('good'), { code: 0, branches: ['check', 'main'], says: undefined }))
test('ship: a build that fails on the preview never goes live', async () => assert.deepEqual(await ship('check'), { code: 1, branches: ['check'], says: undefined }))
test('ship: a live site that does not change is an error', async () => assert.deepEqual(await ship('main'), { code: 1, branches: ['check', 'main'], says: 'To go back' }))
test('ship: a refused upload does not advise going back', async () => assert.deepEqual(await ship('refused main'), { code: 1, branches: ['check', 'main'], says: 'Do not go back' }))
test('ship: a signal during the live upload does not skip the check', async () => assert.deepEqual(await ship('signalled main'), { code: 0, branches: ['check', 'main'], says: undefined }))
test('ship: a signal during the preview stops the run', async () => assert.deepEqual(await ship('signalled check'), { code: null, branches: ['check'], says: undefined }))

// A checkout on an unmerged branch with an unsaved edit. The pretend npm, npx and node write down which commit's files they ran on.
async function shipCopy(mode) {
  const dir = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), 'ship-'))), work = path.join(dir, 'work'), log = path.join(dir, 'log')
  const env = Object.fromEntries(Object.entries(process.env).filter(([k]) => !k.startsWith('GIT_')))
  const git = (...args) => execFileSync('git', ['-c', 'user.name=t', '-c', 'user.email=t@example.com', ...args], { cwd: work, env, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] })
  for (const d of ['work/site/tools', 'bin']) fs.mkdirSync(path.join(dir, d), { recursive: true })
  for (const cmd of ['npm', 'npx', 'node']) {
    fs.writeFileSync(path.join(dir, 'bin', cmd), `#!/bin/bash\necho "${cmd} $* on $(cat which)" >> "${log}"\n[ "$MODE $*" != "failing test" ] || exit 1\ncase "$MODE ${cmd} $*" in "signalled early npm ci" | "signalled late node "*) trap '' TERM; touch "${dir}/ready"; sleep 1; echo "${cmd} finished on $(cat which)" >> "${log}" ;; esac\n`)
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
  const run = spawn('bash', ['site/tools/ship.sh'], { cwd: work, env: { ...env, MODE: mode, PATH: path.join(dir, 'bin') + path.delimiter + env.PATH } })
  let stdout = ''
  run.stdout.on('data', (d) => (stdout += d))
  run.stderr.resume()
  const ended = once(run, 'close')
  if (mode.startsWith('signalled')) {
    while (!fs.existsSync(path.join(dir, 'ready')) && run.exitCode === null) await sleep(20)
    run.kill('SIGTERM')
  }
  const [status] = await ended
  const ran = fs.readFileSync(log, 'utf8').trim().split('\n'), copies = git('worktree', 'list').trim().split('\n').length - 1
  fs.rmSync(dir, { recursive: true })
  return { status, stdout, ran, copies }
}
test('origin/main ships, not the branch or the unsaved edit here, and the note names both', async () => {
  const { status, stdout, ran, copies } = await shipCopy('good')
  assert.equal(status, 0)
  assert.deepEqual(ran.filter((l) => !l.endsWith(' on main')), [])
  assert.match(ran.join('\n'), /^npm ci on[^]*^node .*ship\.mjs/m)
  assert.match(stdout, /M .*which\n\w+ unmerged/)
  assert.equal(copies, 0)
})
test('nothing ships when a check fails, and the copy is still removed', async () => {
  const { status, ran, copies } = await shipCopy('failing')
  assert.deepEqual([status, ran.filter((l) => /ship\.mjs/.test(l)), copies], [1, [], 0])
})
test('a signal during the checks stops the run, once the step at hand has ended in its copy', async () => {
  const { status, ran, copies } = await shipCopy('signalled early')
  assert.deepEqual([status, ran, copies], [130, ['npm ci on main', 'npm finished on main'], 0])
})
test('a signal once ship.mjs runs waits for it', async () => {
  const { status, ran, copies } = await shipCopy('signalled late')
  assert.deepEqual([status, ran.at(-1), copies], [0, 'node finished on main', 0])
})
