// Puts dist/ on a preview address first and checks it there, then puts the same files live and checks again.
// A broken build never reaches readers. Run it through `npm run deploy`, which builds and tests first.
import { spawnSync } from 'node:child_process'
import { randomUUID } from 'node:crypto'
import { writeFileSync } from 'node:fs'
import { setTimeout as sleep } from 'node:timers/promises'

// The test points both at a local server.
const PREVIEW = process.env.SHIP_PREVIEW ?? 'https://check.humanize-writing-site.pages.dev'
const SITE = process.env.SHIP_SITE ?? 'https://humanize.ashwinsathian.com'
const PAGES = ['/', '/tells', '/examples']
const WAIT = Number(process.env.SHIP_WAIT ?? 2000)
process.env.CLOUDFLARE_ACCOUNT_ID ??= '5e8cabf1f94e15e681dfe58d4164a8ed' // a login can reach more than one

const build = randomUUID()

/** What is wrong with a deployed copy, or nothing. */
async function problem(site) {
  const get = (path) => fetch(`${site}${path}?${build}`, { redirect: 'manual', signal: AbortSignal.timeout(15_000) })
  if ((await (await get('/build.txt')).text()) !== build) return 'it does not serve this build'
  for (const page of [...PAGES, '/humanizing-writing.zip']) {
    const answer = await get(page)
    if (answer.status !== 200) return `${page} answers ${answer.status}`
    for (const [, file] of (await answer.text()).matchAll(/(?:src|href)="(\/(?!cdn-cgi\/)[^"?#]+\.(?:js|css|woff2))"/g)) {
      const asset = await get(file)
      await asset.arrayBuffer()
      if (asset.status !== 200) return `${file}, which ${page} loads, answers ${asset.status}`
    }
  }
}

async function deploy(branch, site) {
  // In a process group of its own, so that a signal sent to this run does not end wrangler halfway.
  const { status, stdout, stderr, error } = spawnSync('npx', ['--no-install', 'wrangler', 'pages', 'deploy', 'dist', '--project-name', 'humanize-writing-site', '--branch', branch], { detached: true, encoding: 'utf8', maxBuffer: 1e8, stdio: ['ignore', 'pipe', 'pipe'] })
  console.log(`${stdout ?? ''}${stderr ?? ''}`)
  if (status !== 0) throw Object.assign(new Error(`wrangler pages deploy failed: ${error?.message ?? `exit ${status}`}`), { upload: true })
  let wrong
  for (let i = 0; i < 30; i++) {
    if (i) await sleep(WAIT)
    wrong = await problem(site).catch((e) => e.message)
    if (!wrong) return console.log(`Checked: ${site}`)
  }
  throw new Error(`${site}: ${wrong}`)
}

writeFileSync('dist/build.txt', build)
await deploy('check', PREVIEW)
// Stopping now would leave a new version live unchecked, so from here on a signal only gets an answer.
for (const s of ['SIGINT', 'SIGTERM', 'SIGHUP']) process.on(s, () => console.error(`${s} ignored: this ends by itself once the live site is checked.`))
for (const out of [process.stdout, process.stderr]) out.on('error', () => {}) // whoever read them may be gone
console.error('From here on this cannot be stopped, until the live site is checked.')
try {
  await deploy('main', SITE)
} catch (e) {
  if (e.upload) {
    console.error(`${e.message}\nThe upload to the live site failed, so the version before is most likely still live. Do not go back. Look at the newest deployment with\n  npx wrangler pages deployment list --project-name humanize-writing-site\nand run this again.`)
    process.exit(1)
  }
  // These files just passed on the preview, so the likely cause is the domain or the network, which going back would not
  // mend. Wrangler cannot roll Pages back either.
  console.error(`${e.message}\nThe preview passed and the live site did not. To go back, find the deployment before with\n  npx wrangler pages deployment list --project-name humanize-writing-site\nand choose "Rollback to this deployment" in the Cloudflare dashboard, or deploy the commit before.`)
  process.exit(1)
}
