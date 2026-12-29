# humanize-writing-skill

The shipped skill is `skills/humanizing-writing/`, and installs copy only that folder. Everything else (`site/`, `benchmarks/`, `tools/`, this file) stays in the repository.

## Checks

CI runs the first and the last of these on every pull request. Run the second yourself when the skill folder or the plugin files change.

- `python3 -I tools/check-skill.py`: layout, links, versions, examples and the scripts' self-tests. Add `--tics` for the model-habit tables.
- `bash tools/check-install.sh`: what `npx skills add` copies. `bash tools/check-plugin.sh` does the same for the plugin and makes one small model call.
- Site: in `site/`, `npm test` runs `astro check`, a build, then the tests against `dist/`. After a build, one test file is `node --test tests/fonts.test.mjs`.

## Traps

- `SKILL.md` 2.4.0 is `benchmarks/2.4/guide-final.md` byte for byte, and the published win rates describe that text. A rule change needs its own round: write the preregistration before any task or passage exists, as in `benchmarks/2.4/preregistration.md`. Don't edit the files of a finished round.
- If your `~/.claude/skills/humanizing-writing` is a symlink to this clone, every edit or branch switch changes the live skill in all your sessions.
- The site reads `SKILL.md`, the examples and the test results at build time, so a change to the skill can break the site build.
- A release sets the same version in `skills/humanizing-writing/.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` and the top heading of `CHANGELOG.md`.

## Shipping

`main` takes changes only through pull requests. Merge your own once CI is green, with a normal merge.

Merging deploys nothing. `npm run deploy` in `site/` ships `origin/main`, without asking and whatever is checked out: it builds and tests a clean copy, puts the build on a preview address, checks it there, and only then puts it live and checks again. If it stops, fix what it names and run it again. Run it in the background: it takes minutes, and once it has begun to change the live site it finishes whatever signal it gets.
