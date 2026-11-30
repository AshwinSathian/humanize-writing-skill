# Guide: add the skill to claude.ai

Status: shipped · Tier: brief · Baseline: 282fed8 · Updated: 2026-11-30
Now: shipped; deployed from f38c21f.

## Outcome
A person who has never used a terminal can add the skill to claude.ai (web or desktop app) from one page: download a ZIP the uploader accepts, upload it, check it is working, share it with a team, update it, remove it, and fix the common failures. The page is live at `/claude-ai` and the same guide is in the README under `#use-it-on-claudeai`.
Done when:
- `npm --prefix site test` passes, including the new ZIP checks (top folder `humanizing-writing/`, `SKILL.md` present, entry count equals the tracked files)
- `python3 -I tools/check-skill.py` passes
- `curl -sI https://humanize.ashwinsathian.com/humanizing-writing.zip` returns 200 after deploy
- `curl -s https://humanize.ashwinsathian.com/claude-ai | grep -c '<h1'` prints 1 after deploy

## Decisions
- The site builds `humanizing-writing.zip` from the git-tracked files of `skills/humanizing-writing/` on every build, with the folder at the ZIP root. Reason: claude.ai needs `<skill-name>/SKILL.md` at the top; GitHub's "Download ZIP" nests it two folders deep and no release has a ZIP asset. Built with the build, it cannot drift from the deployed version. Rejected: a release asset, which needs a manual step per release and can go stale.
- The ZIP is made with the system `zip` command, not a new npm dependency. Reason: deploys run locally on macOS, which has `zip`.
- New page `/claude-ai`, linked from the home install section, the FAQ install answer, llms.txt and the README Install section; not added to the top nav. Reason: nav is five topic pages; this is an install route.
- [one-way] Merge the PR and deploy to production. Reason: owner asked for shareable links "once shipped". Decided: owner 2026-11-30
- Every claim about claude.ai comes from Anthropic's help center or docs as read on 2026-11-30; where they say nothing (mobile, replacing an uploaded skill) the guide says so. Reason: a wrong click path strands a reader who cannot debug it.

## Out of scope
- Shortening the SKILL.md `description` (363 characters). The help center states a 200-character limit; claude.com/docs states 1,024. Changing it changes triggering on every surface, so it is the owner's call after a real upload.

## Questions
- None blocking. The owner should do one real upload of the ZIP to confirm the description length is accepted.

## Assumptions
- The README gets the full guide as its own section, not inside a details block, because GitHub is where many readers land.

## Slices

### S1: ZIP, page, README, tested, deployed [done]
Goal: ZIP built and tested, guide on site and in README, PR merged, deployed, live links checked.
Touch: `site/astro.config.mjs`, `site/public/_headers`, `site/src/pages/claude-ai.astro (new)`, `site/src/lib/content.ts`, `site/src/lib/llms.ts`, `site/src/lib/og.ts`, `site/src/pages/index.astro`, `site/tests/dist.test.mjs`, `README.md`, `docs/plans/claude-ai-guide/PLAN.md`
Checks: `npm --prefix site test`, `python3 -I tools/check-skill.py`
- Risk: claude.ai rejects the 363-character description. Detect: owner's test upload. Fallback: owner decides whether to shorten the description; the guide's troubleshooting names the error.
- Risk: Safari unzips the download, leaving a folder. Detect: known Safari default. Fallback: the guide says how to re-compress the folder.

## Log
- 2026-11-30: Plan started at 282fed8. Approved by agent; the deploy door was settled by the owner's request; no gate applied.
- 2026-11-30: Built: ZIP 355 KB, 173 entries under humanizing-writing/. Page checked at 1280 and 390 px. Screenshot showed three words glued to <b>/<code> tags; fixed, and the glued-link test now also covers <b> and <code> before a word and <code> after it, which caught one more on the home page. `npm --prefix site test` 48/48, `python3 -I tools/check-skill.py` ok.
- 2026-11-30: S1 done. PR #8 merged (f38c21f). Deployed (2eef2523.humanize-writing-site.pages.dev). Live: /claude-ai has one h1; humanizing-writing.zip returns 200, application/zip, 355,543 bytes, 173 entries all under humanizing-writing/; llms.txt and the home page link the guide; GitHub renders the README anchor #use-it-on-claudeai. Not done: a real claude.ai upload (description length, 363 characters, against the help center's 200).
