# humanizing-writing

[![Release](https://img.shields.io/github/v/release/AshwinSathian/humanize-writing-skill)](https://github.com/AshwinSathian/humanize-writing-skill/releases) [![License: MIT](https://img.shields.io/github/license/AshwinSathian/humanize-writing-skill)](LICENSE) [![skills.sh](https://img.shields.io/badge/skills.sh-listed-black)](https://skills.sh/ashwinsathian/humanize-writing-skill) [![Stars](https://img.shields.io/github/stars/AshwinSathian/humanize-writing-skill?style=flat)](https://github.com/AshwinSathian/humanize-writing-skill)

A skill that guides how Claude writes prose (docs, reports, emails,
posts, PR descriptions) so it doesn't read as machine-written. It
applies while Claude is writing, and also when you ask Claude to
humanize a draft. It does not change AI-detector scores. It is a
standard [`SKILL.md`](skills/humanizing-writing/SKILL.md), so Codex and Gemini CLI load it too, but every
test of what it does ran on Claude ([other agents](#other-agents)).

[![A paragraph marked up by an editor: stock phrases struck through in red, notes in blue in the margin](https://humanize.ashwinsathian.com/og.png)](https://humanize.ashwinsathian.com)

**[humanize.ashwinsathian.com](https://humanize.ashwinsathian.com)** ·
[AI writing tells in 2026](https://humanize.ashwinsathian.com/tells) ·
[Examples](https://humanize.ashwinsathian.com/examples) ·
[How it was tested](https://humanize.ashwinsathian.com/research) ·
[Compared with other skills](https://humanize.ashwinsathian.com/compare) ·
[FAQ](https://humanize.ashwinsathian.com/faq)

## Install

```bash
npx skills add AshwinSathian/humanize-writing-skill
```

Or, inside Claude Code:

```
/plugin marketplace add AshwinSathian/humanize-writing-skill
/plugin install humanizing-writing@humanize-writing-skill
```

Neither needs an account or a review. [More ways to install, and how to
check it's working](#install-details).

No terminal? [Add it to claude.ai](#use-it-on-claudeai) by uploading one
file.

### Other agents

The skill lives in `skills/humanizing-writing/`, and every install
route copies only that folder. The table says what was checked, because
loading a skill and following it are different things.

| Agent | Install | Checked |
|---|---|---|
| Codex CLI | `npx skills add AshwinSathian/humanize-writing-skill -g -a codex` | **Ran Codex CLI 0.172.0** (25 Nov 2026). `codex debug prompt-input`, which prints what the model is given, lists the skill from `~/.agents/skills`, as `humanizing-writing:humanizing-writing`. |
| Gemini CLI | `npx skills add AshwinSathian/humanize-writing-skill -g -a gemini-cli` | **Ran Gemini CLI 0.71.1** (25 Nov 2026). `gemini skills list` shows it as enabled from `~/.agents/skills`. No extension manifest is needed. |
| Cursor | `npx skills add AshwinSathian/humanize-writing-skill -g -a cursor` | **Not run** (its CLI needs a login). Checked against [Cursor's skills documentation](https://cursor.com/docs/skills) only. |
| GitHub Copilot | copy `skills/humanizing-writing/` to `.github/skills/` in a repo | **Not run.** From [GitHub's documentation](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) only, which gives more than one path. |

Not checked anywhere: whether the rules change GPT or Gemini output.
Every blind round in [`reference/validation-note.md`](skills/humanizing-writing/reference/validation-note.md)
used Claude writers and Claude judges. What is known about those
models' habits is in [`reference/gpt-tics.md`](skills/humanizing-writing/reference/gpt-tics.md)
and [`reference/gemini-tics.md`](skills/humanizing-writing/reference/gemini-tics.md),
with evidence grades.

## Use it on claude.ai

For the claude.ai website and the Claude desktop app, with no terminal.
The same guide, with a copy button for the test prompt, is at
[humanize.ashwinsathian.com/claude-ai](https://humanize.ashwinsathian.com/claude-ai).

1. Download
   [humanizing-writing.zip](https://humanize.ashwinsathian.com/humanizing-writing.zip).
   Leave it zipped: claude.ai takes the ZIP file itself.
2. Open [claude.ai/customize/skills](https://claude.ai/customize/skills).
   In the desktop app, open Customize, then Skills.
3. Click **+**, then **Create skill**, then **Upload a skill**.
4. Choose the humanizing-writing.zip you downloaded.
5. Make sure the switch next to humanizing-writing is on.

From then on Claude reads the skill whenever you ask for prose of a
paragraph or more. You don't have to mention it.

Use that file, not GitHub's green "Download ZIP" button. claude.ai looks
for a folder named `humanizing-writing` at the top of the ZIP, and
GitHub's download buries it two folders deep, so the upload fails. The
site builds its ZIP from `skills/humanizing-writing/` each time it is
published, so the two match.

### If you don't see the upload option

Skills need the setting **Code execution and file creation** (newer
versions of Settings call it **Create and edit files**). On a personal
plan it is under Settings, then Capabilities, and it is on unless you
turned it off. On a Team or Enterprise plan an owner of the organisation
controls it, in Organization settings, then Plugins & skills: Anthropic
turns it on by default for Team, and on Enterprise an owner has to turn
it on. Anthropic's [help center](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
lists every plan, Free included, as able to use custom skills; its
developer documentation still says paid plans only.

### Check that it is working

Start a new chat and paste:

```
Write a short note to my team saying the Friday release moves to Monday because the payment tests failed. Use my humanizing-writing skill.
```

Above Claude's answer, open the steps it took. One of them should be
reading the humanizing-writing skill. The note should give the news
first, say why, and stop, without a line like "Thank you for your
understanding". If nothing mentions the skill, check its switch, and
check you aren't in an incognito chat: Anthropic says Claude can't run
code or create files there, which skills depend on.

### Getting the most from it

- **Ask the way you always do.** "Draft a reply to this email" is
  enough. It stays out of short chat replies, where it has nothing to
  act on.
- **Fix a draft.** Paste it and ask Claude to humanize it. If the draft
  is yours, say what to change; the skill tells Claude to fix only that
  and leave your phrasing alone.
- **Keep your voice.** Paste two or three things you wrote and ask
  Claude to write in that voice. Your habits then win over the rules. In
  a Claude Project, add the samples to the project's files once.
- **Switch it off for one request** by saying so. To switch it off
  everywhere, turn off its switch in Customize, then Skills.

It doesn't get text past AI detectors, and it doesn't check facts: read
what a draft says about your team or your numbers before you send it.

### Desktop, phone, Claude Code, API

- **Desktop app:** same account, same Customize > Skills list.
- **Claude Code:** skills switched on at claude.ai copy across to Claude
  Code 2.1.273 or later when signed in with the same account (not an API
  key). They show under "claude.ai sync" in `/skills` and refresh about
  every ten minutes.
- **Phone apps:** Anthropic's help pages don't say whether uploaded
  skills run there. Upload from a computer, then try the test prompt on
  your phone.
- **API:** keeps its own list of skills; a claude.ai upload doesn't
  reach it.

### Give it to your team

On Team and Enterprise plans: **Share** it with named colleagues from
the skill's menu (they get a view-only copy that follows your updates;
Enterprise can share with a group), **Publish to org** so everyone can
use it (your organisation may review it first, and then manages it), or
ask an owner to add it for every member. Anyone else can follow this
guide.

### Update or remove it

New versions are on the [releases page](https://github.com/AshwinSathian/humanize-writing-skill/releases).
claude.ai has no "replace" button that Anthropic documents, so to
update: in Customize > Skills open the skill's **…** menu, choose
**Delete**, then download the ZIP again and upload it. To remove it, do
only the delete. To pause it, turn its switch off.

### When the upload fails

- **"Skill folder name doesn't match the skill name", or no SKILL.md
  found:** the ZIP came from somewhere else (GitHub's Download ZIP, or
  one unzipped and zipped again under another name). Download the ZIP
  above and upload that.
- **You have a folder, not a ZIP:** Safari on a Mac unzips downloads by
  default. In Safari, open Settings > General, untick "Open 'safe' files
  after downloading", and download again. On Windows, upload the ZIP as
  it is.
- **Anything else:** [open an issue](https://github.com/AshwinSathian/humanize-writing-skill/issues)
  with the exact message and your plan.

### What you are installing

Anthropic advises installing skills only from sources you trust, and
reading what is inside first. This ZIP is the
[`skills/humanizing-writing/`](skills/humanizing-writing/) folder: text
([`SKILL.md`](skills/humanizing-writing/SKILL.md), examples, test
records) and nine small Python files. `scripts/measure.py` counts things
like sentence length in text you give it, and the other eight rebuild
the published tests. They use only Python's standard library, none
connects to the internet, and [`SKILL.md`](skills/humanizing-writing/SKILL.md)
never asks Claude to run them while you write.

### If your organisation blocks uploads

Create a Claude Project and paste the text of
[`SKILL.md`](skills/humanizing-writing/SKILL.md) into its instructions.
Every chat in that Project gets the rules, but not the examples or
reference files, and only inside that Project.

## Example

One of four worked examples in [`examples/`](skills/humanizing-writing/examples/) (full annotations there):

**Before:**
> Rate limiting plays a crucial role in maintaining the stability and
> reliability of modern APIs. It's not just a defensive measure — it's a
> foundational component of good API design... Despite the added
> complexity it introduces, rate limiting remains a testament to
> thoughtful, resilient system design.

**After:**
> Rate limiting exists because one misbehaving client can overwhelm
> resources that every client shares, and the failure then spreads to all
> of them. With a limit in place, that client's extra requests are
> rejected (HTTP 429) and the others keep working... It also makes the
> API more complex.

The rewrite states the mechanism the original buried, and adds no fact
the original did not have. [`examples/`](skills/humanizing-writing/examples/) also has two 2026-style drafts
(one all fragments and "load-bearing", one a single 61-word sentence)
and a note in each file on what the 1.x rewrite got wrong.

## What it tells Claude

Text reads as machine-written when every choice in it would suit any
reader and any subject. The thirteen rules in [`SKILL.md`](skills/humanizing-writing/SKILL.md) point Claude at
this reader and this subject:

- **Claims.** Specific and checkable: the number, the command, the
  file, the error text. Each thing said once.
- **Words.** The plain verb and the common word, and the fact where a
  figure of speech was standing in for it.
- **Sentences.** Length follows the content. Asides go in commas or
  parentheses. A doubtful claim gets one hedge.
- **Endings and structure.** Stop when the content stops. Lists for
  what a reader scans, paragraphs for the rest.

One rule never yields: Claude does not invent a figure, quote,
incident, or source to sound specific. The others are defaults, and
[`SKILL.md`](skills/humanizing-writing/SKILL.md) names ten cases where they give way, among them API
reference, legal text, fiction, marketing copy, someone else's writing,
and your own voice.

## What it doesn't do

**It is written for human readers and does not get text past AI
detectors.** Current detectors are trained classifiers that key on how
an instruction-tuned model writes, which a style guide does not change
([`reference/research/2026-update.md`](skills/humanizing-writing/reference/research/2026-update.md) §3). If you need a detector score,
this is the wrong tool.

It also doesn't ban words. An em dash is fine where a comma would hide
the break, and "delve" is fine where you mean it.

## Tested blind

**25 December 2026: the newest models.** 12 new tasks in five kinds,
with Claude Haiku 5.5, Sonnet 5.6, Opus 5.6 and Fable 5.2 writing and
three Claude judges comparing pairs blind. The 2.4.0 rules beat 2.3.0
by 31 pairs to 13 (Opus 5.6 writing: 8 to 3) and beat no skill by 34 to
12, with invented content in 16 passages against 33. Two things went
against the skill. 2.3.0 lost to no skill on write-ups of work, 5 pairs
to 7, because the judges preferred headings and lists; 2.4.0 won that
kind 7 to 5, which is too close to call fixed. And a rule written for
those write-ups failed its test and was left out. Against no skill, the
gain is largest for Haiku (12 to 0) and smallest for Opus 5.6 (7 to 5).
Counts, quotes and limits:
[`benchmarks/2.4/result.md`](benchmarks/2.4/result.md).

**December 2026: a benchmark with a sealed half.** 24 new tasks in four
kinds (drafts; rewrites of AI-style text; "humanize this" on text people
wrote before 2020; messages built from supplied material that hides an
instruction aimed at an AI), half of them sealed until the end. Claude
Haiku, Sonnet and Opus 5.5 wrote with no settings, rules or other
skills loaded, and three Claude judges compared pairs blind. Writing
with the skill beat writing without it: 2.2.1 won 26 pairs to 10 on
the tune half, and the candidate below won 28 to 8 on the sealed half.
The candidate, a larger 3.0.0 rewrite, then lost to 2.2.1 on the sealed
half (16 pairs to 18), mostly by leaving AI-style lines in rewrites. So
2.3.0 is 2.2.1 plus the two changes that won on messages built from
supplied material. That exact text was not run on either half.
Counts, quotes and limits:
[`benchmarks/3.0/result.md`](benchmarks/3.0/result.md).

**Earlier rounds.** Fresh Claude instances wrote three pieces with no skill, with version
1.1.1, and with the current rules. Model judges read shuffled pairs
with no labels and said which they would rather publish. Sonnet and
Opus wrote the first round (2.0.0, 12 pairs). Haiku wrote the second
(2.1.0, 6 pairs), which added a Haiku judge.

| Skill preferred over no skill | Opus judge | Sonnet judge | Haiku judge |
|---|---|---|---|
| Sonnet and Opus writing | 5 of 6 | 5 of 6 | not run |
| Haiku writing | 3 of 3 | 3 of 3 | 3 of 3 |

| Skill preferred over 1.1.1 | Opus judge | Sonnet judge | Haiku judge |
|---|---|---|---|
| Sonnet and Opus writing | 5 of 6 | 4 of 6 | not run |
| Haiku writing | 3 of 3 | 2 of 3, one tie | 2 of 3 |

In the first round it lost the pull request description to the
no-skill passage with both judges: the 2.0.0 one was a "Summary" and
"Changes" skeleton whose bullets repeated the summary. In the Haiku
round, two of three judges flagged the skill's feature-flag passage for
stating the team's current practice as fact, which the rule against
inventing should have stopped. A follow-up test on four new tasks
found the same slip in 2 of 9 passages. A reworded rule brought that to
1 of 9, which was short of the bar set before the test ran, so the rule
was left alone
([`reference/held-out-invention-test/`](skills/humanizing-writing/reference/held-out-invention-test/result.md)).
If Claude drafts something addressed to your own team, check what it
says about that team.

A rule on labels a writer coins while working ("H2", "Plan B") was
tested the same way on 25 November 2026 and not adopted. With it, 3 of
12 passages still had a term the reader could not decode, the same as
without it, and the bar was 1
([`reference/held-out-labels-test/`](skills/humanizing-writing/reference/held-out-labels-test/result.md)).

The samples are small, the judges are Claude models, and the rules were
revised after earlier drafts did badly on the same three tasks. The
pairs, the keys, the losses, and the limits are in
[`reference/validation-note.md`](skills/humanizing-writing/reference/validation-note.md).

## Why this one

Most public humanizer skills reduce to a banned-word list: swap "delve"
for something else, cap em dashes, and call it done. That works until
the list goes stale, and it goes stale fast ([`reference/research.md`](skills/humanizing-writing/reference/research.md)
§3). Wikipedia's own list of AI vocabulary is now sorted by model era,
and its list for mid-2025 onward is four words, one of which was on its
2023 list.

The tells have moved since 2023. Current models have mostly dropped
"delve" and now show long noun-heavy sentences, metaphor in place of
plain statement, and short closing lines written for effect. Version
1.x of this skill did not cover those, and its own rewritten examples
contained some of them. Version 2.0.0 (October 2026) rewrote the rules
against 2026 sources. [`reference/research/2026-update.md`](skills/humanizing-writing/reference/research/2026-update.md) has the
detail.

| | This skill | The widely used alternatives |
|---|---|---|
| When it runs | While Claude writes, and on request over a draft | Over a finished draft |
| Loaded per use | About 1,500 words | About 4,200 words (blader/humanizer) |
| Genre handling | Ten named cases in a Scope section | One paragraph, or none |
| Testing | 18 blind pairs in two rounds, 192 on a 24-task benchmark with a sealed half, then 192 on the newest Claude models; Claude writers and judges | blader/humanizer reports 16 of 16 in a blind preference test |

The last row is where this skill is weaker, and
[blader/humanizer](https://github.com/blader/humanizer) is the better
choice if you want the best-tested rewrite tool.
[`reference/oss-skills-review.md`](skills/humanizing-writing/reference/oss-skills-review.md) has the teardown of 13 public skills
and what this one took from them.

## Your own voice

Ask Claude to learn your voice and it follows
[`reference/voice.md`](skills/humanizing-writing/reference/voice.md). It
gathers samples from links you give it, files or folders you name, or,
if you say yes, a search of places on your computer you approve (a blog
repo, exported notes, your commit messages). It asks which pieces had AI
help and leaves those out, because a profile built on assisted text
teaches the habits this skill removes. `scripts/measure.py --join`
counts your sentence lengths, questions, dashes, contractions and
pronouns, Claude adds what the counts miss (how you open and end, your
stance), and the profile is saved outside the skill's folder so updates
don't replace it. Later, `measure.py --against draft.md your-samples/*`
shows where a draft differs from you.

When Claude drafts from a profile or a sample, your habits outrank the
style rules: if you use dashes, rhetorical questions, or "not X but Y",
the draft does too, at about your rate.
[`examples/voice-profile-ashwin-sathian.md`](skills/humanizing-writing/examples/voice-profile-ashwin-sathian.md)
is a worked profile with no quoted text. `measure.py --join` over the
104 notes it was built from reproduces every figure in it. It gets
stance and person right and rhythm only partly, and the file lists the
misses.

## Install details

<details>
<summary>Symlinked clone, try without installing, verify, uninstall</summary>

**As a symlinked clone.** Clone the repo, then symlink its skill folder
into your Claude Code skills directory:

```bash
git clone https://github.com/AshwinSathian/humanize-writing-skill.git
ln -s "$(pwd)/humanize-writing-skill/skills/humanizing-writing" ~/.claude/skills/humanizing-writing
```

The symlink means editing the cloned repo updates the live skill
directly: pull to update, no reinstall step. Before 2.2.1 the skill sat
at the repo root, so a symlink made then points at a folder with no
[`SKILL.md`](skills/humanizing-writing/SKILL.md) after you pull. Remove it and run the `ln -s` line above.

**Try it without installing anything:**

```bash
claude --plugin-dir /path/to/humanize-writing-skill/skills/humanizing-writing
```

**About the plugin marketplace.** The repo root has
`.claude-plugin/marketplace.json`, which lists one plugin whose source
is `skills/humanizing-writing/`, where the plugin's own manifest
(`.claude-plugin/plugin.json`) sits beside [`SKILL.md`](skills/humanizing-writing/SKILL.md). So it's a
self-contained plugin marketplace of one, and installing the plugin
copies only the skill folder. It is not submitted to Anthropic's official
community marketplace (`@claude-community`), which requires a
submission review. This repo's own marketplace gets you the same
install at the price of one extra `marketplace add` command.

**Verify it's working.** After installing, ask Claude something like
"what skills do you have available?" or give it a short, obviously
AI-toned paragraph and ask it to write something similar. A working
install should visibly avoid the tells in [`SKILL.md`](skills/humanizing-writing/SKILL.md)'s quick-reference
table. The skill triggers on prose of a paragraph or more; it is not
meant to fire on a one-line commit subject or a chat reply. If it
doesn't trigger: for the symlink method, confirm it resolves
(`ls -la ~/.claude/skills/humanizing-writing`); for `--plugin-dir`,
confirm the flag points at `skills/humanizing-writing/`, not the repo
root; for
the marketplace method, run `/plugin list` and confirm
`humanizing-writing@humanize-writing-skill` shows as enabled.

**Uninstalling.** Symlink: remove it
(`rm ~/.claude/skills/humanizing-writing`). `--plugin-dir`: drop the
flag. Marketplace install:
`/plugin uninstall humanizing-writing@humanize-writing-skill`, and
`/plugin marketplace remove humanize-writing-skill` if you added the
marketplace only for this. None of these leave other state behind. To
disable it for one request without uninstalling, tell Claude directly.
Per [`SKILL.md`](skills/humanizing-writing/SKILL.md)'s own "Scope" section, an explicit user instruction
overrides the skill's defaults.

</details>

## What's in here

```
skills/humanizing-writing/     # the skill: everything an install copies
  SKILL.md                     # the skill itself, lean and always-loadable
  .claude-plugin/plugin.json   # plugin manifest (claude plugin validate skills/humanizing-writing --strict)
  reference/research.md        # research synthesis: what the literature actually says
  reference/research/          # raw, fully-cited research reports, and the 2026 updates behind 2.x
  reference/claude-tics.md     # habits of current Claude models, dated, with evidence tiers
  reference/gpt-tics.md        # the same for GPT models
  reference/gemini-tics.md     # the same for Gemini models (thin evidence, and it says so)
  reference/oss-skills-review.md # teardown of 13 existing public humanizer skills
  reference/validation-note.md # blind comparisons against no skill and against 1.1.1 on Haiku, Sonnet, and Opus, with the losses
  reference/validation-*/      # the blind pairs, keys, judges' answers and prompts for each round
  reference/held-out-*/        # pre-registered tests of single rule changes, with results
  reference/voice.md           # how to build a voice profile from links, files or a local search
  examples/                    # worked before/after passages, and an example voice profile
  scripts/measure.py           # prose metrics, --diff (what a draft added and dropped), --join and --against for voice (stdlib, no verdicts)
  LICENSE                      # a copy, so the notice travels with every install
.claude-plugin/marketplace.json # self-hosted marketplace, one plugin: skills/humanizing-writing
CHANGELOG.md                   # what changed each version, and why
benchmarks/3.0/                # the December 2026 benchmark: tasks, guides, passages, judges, tally, result, trigger test
benchmarks/2.4/                # the 25 December round on Fable 5.2, Opus 5.6 and Sonnet 5.6: same layout
benchmarks/regressions/        # recorded misses as runnable cases
tools/                         # repo checks: layout and links, what each install route copies
site/                          # source of humanize.ashwinsathian.com (Astro, static); not part of the skill
```

[`SKILL.md`](skills/humanizing-writing/SKILL.md) stays short on purpose: it loads into context whenever the
skill triggers. The [`reference/`](skills/humanizing-writing/reference/) directory carries the depth: full source
citations, credibility notes, and the reasoning behind every design
decision, so nothing in [`SKILL.md`](skills/humanizing-writing/SKILL.md) has to be taken on faith.

## Research

It's built from three research passes (academic detection literature,
editorial and practitioner style guides, and a cross-referenced catalog
of 27 specific AI-writing tells), a teardown of 13 existing public
humanizer skills, and three adversarial review rounds.

[`reference/research.md`](skills/humanizing-writing/reference/research.md) is the entry point, with
[`reference/research/2026-update.md`](skills/humanizing-writing/reference/research/2026-update.md) as its correction for current
models. The first is a synthesis of stylometry and
AI-text-detection research (DetectGPT, Binoculars, watermarking studies,
lexical-marker research on the "delve" phenomenon), Wikipedia's
crowd-audited "Signs of AI Writing" essay, and classic prose craft guidance
(Orwell, Strunk & White). It also documents where "sound human" advice
conflicts with good writing and resolves in favor of the latter: this
skill never bans ordinary correct vocabulary, never states an invented
numeric threshold, and never asks Claude to add unearned specifics.

Two essays cover the thinking at more length:
[Why word lists fail](https://ashwinsathian.com/writing/why-humanize-my-writing-tools-dont-work)
(August 2026) and
[What changed in 2.0.0, and why](https://ashwinsathian.com/writing/the-ai-tells-moved-my-tool-for-avoiding-them-hadnt)
(October 2026).

## Something read wrong, or didn't apply?

This skill makes judgment calls, and judgment calls are sometimes wrong.
A prior adversarial round caught it stripping a marketing page's closing
line before that got fixed ([`reference/validation-note.md`](skills/humanizing-writing/reference/validation-note.md) has the full
account, including the miss). If it mangles something, [open an
issue](https://github.com/AshwinSathian/humanize-writing-skill/issues/new/choose)
with the before/after text; that's more useful than a star. Pull requests
that add a sourced tell, a genre gap, or a false-positive case are
welcome. The bar is the same one this skill holds itself to: trace it to
something real, not a hunch.

This README and the project site were written with the skill.

## License

MIT. See `LICENSE`.
