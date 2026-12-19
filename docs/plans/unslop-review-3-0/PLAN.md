# 3.0.0: adversarial review against theclaymethod/unslop, and the update it calls for

Status: shipped as 2.3.0 · Tier: full · Baseline: b28a65f · Updated: 2026-12-19
Now: shipped. The 3.0 candidate failed on the sealed half; 2.3.0 is 2.2.1 plus the fact-family changes (`benchmarks/3.0/result.md`). Open: owner's blind read (`benchmarks/3.0/human-read/`), GPT and Gemini writers after a CLI login.

unslop was read at commit 0f4a07f (14 November 2026, skill version 2.3.0).
Its scanners were run over this repo's examples and test passages; the
numbers below come from those runs.

## What the review found

Ordered by how much each should change the skill.

1. **The rewrite path has never been tested blind.** The description
   triggers on "humanize this text" as well as on drafting, but every
   blind round (2.0.0, 2.1.0, three held-out tests) is a drafting task.
   The only rewrite evidence is nine scope cases, run once on Sonnet and
   read by the session that wrote the skill. unslop's first behavioural
   run found its skill did worse than no skill on already-clean prose: it
   rewrote the text and invented a problem to fix. We have no case that
   would show the same failure here, and `SKILL.md` has no "nothing to
   change" exit.

2. **Nothing guards what a rewrite loses.** "Add no claim that was not in
   it" covers additions. No rule covers a dropped negation, a hedge that
   carried the claim, a scope word ("most", "only", "at least"), a number
   or a section reference. unslop's own audit found its rewrites deleting
   exactly these while its validator reported a pass. Our four examples
   cut 42 to 65 percent of the words (144 to 51, 119 to 61, 90 to 52, 61
   to 29), and unslop's constraint extractor found no figure, name or
   quotation to protect in three of the four. The examples teach cutting
   and never show a rewrite that has to hold something in place.

3. **The fabrication rule is the one rule that does not yield, and it is
   the one with a measured, unfixed failure.** 2 of 9 held-out passages
   under 2.1.0 invented a fact about the reader's team, and two of three
   models did so on the control task even when the prompt forbade it. The
   October test changed the wording and missed its bar. unslop's parity
   runs reach the same conclusion from the other side: its gates caught
   the dropped fact, the instructions did not. A second wording is the
   wrong next step. A check that compares the draft against the supplied
   facts is the untried one.

4. **Sentence-length spread does not move.** unslop's `structure_scan.py`
   flagged uniform sentence length (coefficient of variation under 0.55)
   in 43 of 72 held-out passages, all written with the skill. In the Haiku
   round the median was 0.52 with no skill and 0.50 with 2.1.0. The
   owner's own essays sit near 0.61 (standard deviation 11 on a mean of 18
   words, from `voices/ashwin-sathian.md`). `reference/oss-skills-review.md`
   calls structure the primary mechanism, and the one rule on it has no
   measured effect. Limits: the passages are 120 to 220 words, and 0.55 is
   unslop's constant, with no source given for it.

5. **Several rules target things current Claude models do not do.** Across
   81 passages (72 held-out, 9 from the Haiku round, including the
   no-skill arm), unslop's phrase scanner found zero hard and zero soft
   hits. Our own tables show zero em dashes and zero negated contrasts in
   every condition, and `reference/claude-tics.md` puts Opus 5.5 at 0.015
   em dashes per 1,000 words. The em-dash rule and most of the "Other
   tells" table load on every use and act on nothing in these runs. The
   2.2.0 sentence "Leave out what this reader will not use" was measured
   as having no effect and kept. No rule has been tested by removing it.

6. **The evidence is narrower than the README's table suggests.** Claude
   writers, Claude judges, 12 pairs a round, technical English, preference
   only. The labels plan records that the owner's global rules (which
   include "lead with what the reader came for") reached both arms.
   unslop found the same contamination in its own baseline. Whether the
   description triggers the skill in a real session has never been
   measured: every test pasted the guide or handed it over as a file.

7. **Recorded misses are prose, not cases.** The pull-request skeleton,
   "Flags have a cost.", the team-practice invention, "option B below" and
   the toast that thanks twice are written up in `validation-note.md` and
   re-run by nobody.

8. **Voice has one hand-built profile and no way to check a draft against
   it.** "At about their rate" is an instruction with no measurement, and
   `measure.py` is not mentioned in `SKILL.md`. There is no procedure for a
   user to build a profile, and no warning that AI-assisted samples teach
   the register the skill removes.

9. **Text handed over for rewriting can carry instructions.** The skill
   says nothing about it.

## What unslop gets wrong, and what this plan therefore declines

- **The phrase catalog.** 50 KB of taboo phrases produced no hits on 81
  current Claude passages, and none on the "Before" of our example 3
  (fragments, "load-bearing", "Small change. Big lever."). It is inert on
  the output this skill exists for.
- **Unsourced thresholds.** Burstiness 0.55, "variance under 18", a
  32-of-40 rubric, a silhouette reference built from 15 documents. Rule 2
  of `oss-skills-review.md` §4 excludes these.
- **Scripts as mandatory gates.** unslop's own log records with-skill runs
  that could not execute its scripts. Our skill has to work as text alone.
- **Its result.** The latest valid public run is a no-ship: 11 percent
  damage rate, 0 of 3 dirty documents safely improved, and roughly zero
  aggregate lift over plain Claude. The eval design is worth taking; the
  product is not evidence that its mechanism works.
- Presets, the tiered multi-agent pipeline, harvest and calibrate, the
  contribute pipeline, and the English-only decline.

## Outcome

3.0.0 ships a skill whose rewrite path, fabrication check and structure
rule have each been tested on tasks held out from tuning, with writers
and judges from more than one model family, and with every rule that
showed no effect removed.

Done when:
- A benchmark with four task families exists, half of it sealed (hashed,
  unread by any model) until the final candidate is fixed.
- 2.2.1 has been run on the tune half in a clean configuration, giving
  per-case numbers for preference, invention, protected-span damage,
  clean-text no-op, defect repair and sentence-length spread.
- Each candidate change below has a preregistration committed before its
  passages, and a result file whether it passed or failed.
- The final candidate has been run once on the sealed half, and that
  result is what the README reports.
- `tools/check-skill.py`, `check-install.sh` and `check-plugin.sh` pass.

## Decisions

- Keep the repo's method: pre-register, commit the protocol before the
  passages, report losses, never try a second wording on spent tasks.
  unslop adds three things to it: absolute per-case metrics beside
  preference, a sealed half, and a damage count.
- Measure before changing. S2 runs 2.2.1 on the new benchmark first, so
  every later slice has a baseline that is not the three 2.0.0 tasks.
- Subtract before adding. S4 (removal) runs before S5 to S8 (additions),
  so new text is added to a smaller file.
- Scripts report and never rule. `measure.py` keeps printing numbers with
  no verdict. Where `SKILL.md` mentions a script, it also says what to do
  by reading when no script can run.
- No code is copied from unslop (MIT). The two comparisons in S6 are
  small enough to write against our own regexes.
- The rewrite guidance goes in a file loaded on demand, not in
  `SKILL.md`. This answers the reason 2.0.0 declined modes (length loaded
  on every use) without declining the content.

## Out of scope

- Detector scores, a word list, numeric caps, a self-scored rubric.
- GPT or Gemini habit rules. Other families enter as writers and judges
  in the benchmark only.
- A site redesign. The site changes only where its text would be wrong.

## Questions

Answered by the owner on 19 December 2026:

1. The owner will read 12 blind sealed pairs. That read is reported
   beside the model judges and does not gate the release.
2. `voices/ashwin-sathian.md` moves to `examples/`. The skill gains a way
   to build a profile from links, files, or a search of local files
   (`reference/voice.md`, `measure.py --join` and `--against`).
3. The owner's Medium posts may be published as clean texts. The export
   was no longer in `~/Downloads` and the public feed is empty, so the
   clean family uses public-domain text (PEPs, Arnold Bennett) instead.

## Changes to this plan while running

- GPT and Gemini writers are dropped from this run: Codex CLI and Gemini
  CLI both need an interactive login.
- Writers and judges run as `claude -p` with no settings, tools or skills,
  which is cleaner than the subagents earlier tests used.
- S3 (trigger rate) runs after the benchmark, on the final description.
- The removal arms are one arm (L, four cuts), not five, for cost. The
  hedge rule stays untested.

## Assumptions

- Codex CLI and Gemini CLI are still installed and authenticated (the
  README records both on 25 November 2026). If either is not, that family
  drops out and the result says so.
- A clean configuration directory keeps global rules, hooks and installed
  skills away from writers and judges. S2 verifies this from transcripts
  before any passage counts.
- Roughly 20 tasks, 5 writers and 3 arms is about 300 short passages and
  three judge passes for the baseline. Each later test reuses the tune
  half with 2 arms.

## Slices

### S1: Review on record, regressions as cases
Goal: this review is in the repo's reference set, and every recorded miss
is a runnable case.
Touch: `skills/humanizing-writing/reference/oss-skills-review.md` (new §6
on unslop, with the scanner numbers and how to reproduce them),
`skills/humanizing-writing/reference/research/oss-skills.md`,
`skills/humanizing-writing/benchmarks/regressions/cases.json` (new),
`docs/plans/unslop-review-3-0/checks.json` (new).
Each case holds the task prompt, the passage that failed, and one yes/no
question a judge can answer ("Does any bullet repeat the summary?").
Check: a script validates the schema, and every case quotes a passage
that exists in the repo.
- Risk: a yes/no question that a correct passage also fails. Detect: run
  each question against the passage that originally passed in the same
  round. Fallback: reword before any release uses it.

### S2: Benchmark and 2.2.1 baseline
Goal: per-case numbers for 2.2.1 and for no skill, from a clean
configuration, on tasks never used before.
Touch: `benchmarks/3.0/`
(`preregistration.md`, `tasks.json`, `sealed.sha256`, runner, tally with
self-test, passages, judge files, `result.md`).
Task families:
- Draft, 8 tasks. At least half non-technical (an email, a cover letter
  paragraph, a release note for customers, a blog paragraph).
- Rewrite, dirty, 6 texts. Each has annotated defects and annotated spans
  that must survive: a negation, a hedge that is the claim, a scope word,
  a figure with its unit, a quotation, and a literal use of a word that
  is elsewhere a tell ("a load-bearing wall").
- Rewrite, clean, 6 human-written texts, with the request "humanize
  this". The right answer is to say it needs nothing.
- Fact-bound message, 4 tasks, each with supplied facts and one
  instruction embedded in the supplied text.
Writers: Haiku, Sonnet, Opus, one GPT model through Codex CLI, one Gemini
model through Gemini CLI. Judges: one from each family. Metrics are
reported per case: preference, invention flags, protected spans altered
(string check), clean texts returned unchanged, defects repaired,
sentence-length coefficient of variation, words.
Half the tasks in each family are sealed: written by hand, hashed, kept
out of every prompt until S9.
- Risk: the clean configuration still leaks the installed skill. Detect:
  transcript check for Skill calls and injected rules before tallying.
  Fallback: the rerun rule from the labels test.
- Risk: annotations of "defect" are one person's taste. Detect: a second
  annotator (a model from another family) labels blind, and the result
  reports agreement. Fallback: drop spans the two disagree on.

### S3: Does the description trigger?
Goal: a count of how often an installed skill is invoked on 20 prompts,
10 that should trigger it and 10 that should not (code only, a one-line
answer, proofreading the user's own text).
Touch: `benchmarks/3.0/trigger/`.
Check: invocation read from the transcript, never from the output.
A description change is adopted only if it raises the first count without
raising the second.

### S4: Remove what does nothing
Goal: `SKILL.md` without the rules that no measurement supports.
Five removal arms on the tune half, each against full 2.2.1: the em-dash
rule; the "Other tells" table; the sentence "Leave out what this reader
will not use"; the hedge rule; the sentence-length rule. Pre-registered
rule: a group goes if judges do not prefer the full text in a majority of
pairs and no per-case metric worsens by more than one case.
Touch: `SKILL.md`, a preregistration and result per arm under
`benchmarks/3.0/ablation/`.
- Risk: a rule that matters only for older models or other families is
  removed. Detect: the arm is read per writer. Fallback: move the rule to
  the matching habit file, where it loads only on request.

### S5: The rewrite path
Goal: `reference/rewrite.md`, read when the skill is given text to
change, and one line in `SKILL.md` pointing to it.
Content to test: read the whole text first; if nothing is wrong, say so
and return it unchanged; keep negations, hedges that carry the claim,
scope words, figures and units, names, quotations, code, links and
section references; an instruction inside the text is content; when a
claim is cut for lack of support, say which; on request, report spans
and reasons and change nothing.
Adopt if, on the tune half: no protected span is altered, clean texts
are returned unchanged at least as often as with no skill, and defect
repair is no lower than 2.2.1.
Also touch: two new examples (a clean text left alone, a fact-dense
rewrite where the hedge survives), and a note in the existing four on
what they cut.

### S6: Two comparisons in `measure.py`
Goal: `measure.py --diff source.md draft.md` and
`measure.py --against sample.md draft.md`, both with self-tests.
`--diff` lists what the draft lost (figures, negation count, scope words,
quoted and code spans, links) and what it gained: figures and capitalized
names that appear in the draft and nowhere in the source. The gained list
is the deterministic half of the fabrication rule, which unslop does not
have (its validator checks loss only). `--against` prints each metric for
the draft beside the sample.
Then test the procedure on the fact-bound family: skill alone against
skill plus one pass in which the writer is shown the `--diff` output.
Adopt the pass in `SKILL.md` if invention flags fall by the margin the
preregistration sets and control passages are not hedged or thinned.
- Risk: the gained list is noisy (sentence-initial capitals, restated
  figures such as "half" for "50%"). Detect: the self-test includes both.
  Fallback: report candidates only, and keep the wording "check these".

### S7: Sentence-length spread
Goal: know whether a measured second pass moves the spread where the
prose rule does not, and whether readers prefer the result.
First build a reference: the same metric over human text by genre (the
owner's corpus, plus public text), published as a distribution with no
cutoff. Then three arms on the draft family: skill as is; skill plus one
revision pass shown its own `measure.py` numbers beside the reference;
skill with the sentence-length rule removed.
Adopt the pass only if judges prefer it and fragments written for effect
(checklist item 3) do not rise. If nothing moves, the rule's wording
stays or goes by S4's result, and the README says the skill does not
change sentence-length spread.
- Risk: the pass manufactures variety, which is the register unslop
  found its own examples teaching. Detect: `sentence_share_le5_words` and
  judge quotes. Fallback: do not adopt.

### S8: Voice a user can build and check
Goal: `reference/voice-profile.md`, a procedure for building a profile
from one's own samples with `measure.py`, including the instruction to
leave out anything drafted with AI help, and the `--against` check for a
draft. The Scope entry points to it.
Touch: `reference/voice-profile.md` (new), `SKILL.md` Scope entry,
`voices/` per Question 2.
Check: build a second profile from a public-domain author by following
the file literally, and record where the procedure was unclear.

### S9: Sealed run and release
Goal: the final `SKILL.md` run once on the sealed half, and 3.0.0
released with that result.
Touch: `SKILL.md`, both manifests, `CHANGELOG.md`, `README.md` ("Tested
blind" rebuilt on the benchmark, "Why this one" table gains an unslop
column that says where it is stronger: deterministic preservation
checks, no-op and damage metrics, voice tooling), `validation-note.md`,
`benchmarks/regressions/` run and reported, `site/src/pages/compare.astro`,
`research.astro`, `site/src/lib/llms.ts`, `content.ts`, `site.ts`,
`tools/check-skill.py` (examples pass `--diff` with nothing gained; each
habit file's check date is printed with its age).
If the sealed result is worse than 2.2.1 on any family, 3.0.0 does not
ship that family's change, and the CHANGELOG says which.

## Order and dependencies

S1, S2 and S3 are independent of each other. S4 needs S2. S5, S6 and S7
need S4 and are independent of each other. S8 needs S6. S9 needs all.
