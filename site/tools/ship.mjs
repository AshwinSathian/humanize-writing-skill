// Puts dist/ on a preview address first and checks it there, then puts the same files live and checks again.
// A broken build never reaches readers. Run it through `npm run deploy`, which builds and tests first.
import { execFileSync } from 'node:child_process'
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
  execFileSync('npx', ['--no-install', 'wrangler', 'pages', 'deploy', 'dist', '--project-name', 'humanize-writing-site', '--branch', branch], { stdio: ['ignore', 'inherit', 'inherit'] })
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
try {
  await deploy('main', SITE)
} catch (e) {
  // These files just passed on the preview, so the likely cause is the domain or the network, which going back would not
  // mend. Wrangler cannot roll Pages back either.
  console.error('The preview passed and the live site did not. To go back, find the deployment before with\n  npx wrangler pages deployment list --project-name humanize-writing-site\nand choose "Rollback to this deployment" in the Cloudflare dashboard, or deploy the commit before.')
  throw e
}
