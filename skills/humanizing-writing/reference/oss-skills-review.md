# OSS Humanizer-Skill Teardown

Condensed from `reference/research/oss-skills.md`, which surveys 13 existing
published "humanize writing" skills/prompts in full detail with live
GitHub metadata. This file draws the design implications for
`humanizing-writing`.

The table and sections 2 to 4 describe these skills as surveyed in
August 2026. Section 5 records what had changed by October 2026 and what
2.0.0 took from it.

## 1. Surveyed skills

| Skill | Stars | Core mechanism | Notable for |
|---|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | 36,148 | Wikipedia-derived 35-pattern list | Best false-positive guardrails; voice-matching from user sample |
| [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | 3,070 | Tiered word list + rewrite/detect/edit modes | Cites real detector false-positive research; prompt-injection defense |
| [harshaneel/humanize](https://github.com/harshaneel/humanize) | 365 | 9 "humanization levers" | Only one with a real benchmark (cross-validated against Binoculars); honest about its ceiling |
| [jalaalrd/anti-ai-slop-writing](https://github.com/jalaalrd/anti-ai-slop-writing) | 370 | Banned words + hard numeric thresholds | Good specificity-over-vagueness instinct, undercut by invented thresholds and a "hide the rules" instruction |
| [matsuikentaro1/humanizer_academic](https://github.com/matsuikentaro1/humanizer_academic) | 164 | Domain-specialized (medical academic) fork | Best genre-aware false-positive handling found |
| [jpeggdev/humanize-writing](https://github.com/jpeggdev/humanize-writing) | 49 | 8-pass editing process | "Pattern stacking" (don't over-count one tell as three) |
| [gregorymm/humanize-text](https://github.com/gregorymm/humanize-text) | 6 | Figma/UX-copy scorer | Only genuinely distinct application niche (product copy, not prose) |
| [lguz/humanize-writing-skill](https://github.com/lguz/humanize-writing-skill) | 27 | 3-pass, LLM-agnostic prompt | Transparent sourcing, marred by one unverifiable "CMU research" citation |
| [haidrrrry/humanize-ai-writing](https://github.com/haidrrrry/humanize-ai-writing) | 9 | Prompt + deterministic CLI linter | Novel delivery mechanism (scriptable, CI-wireable); honest "doesn't beat detectors" scoping |
| [avectats7/anti-ai-writing](https://github.com/avectats7/anti-ai-writing) | 3 | 5-step workflow, EN/ES | Bilingual; "Notes on anything debatable" output block |
| [aaaronmiller/humanize-writing](https://github.com/aaaronmiller/humanize-writing) | 5 | 3-layer banned-word/pattern/tone | Has a genuine third-party skill-quality audit in its issues (93/100 vs. Anthropic's authoring rubric) |
| [shaswatco/anti-ai-writing-style](https://github.com/shaswatco/anti-ai-writing-style) | 2 | Flat banned-word list | Clearest negative example: bans ordinary technical words outright, on a false absolute-detection claim |
| Sabrina Ramonov's humanizer prompt (2024) | — | ~11-line paragraph | Predates the SKILL.md wave; useful "before" baseline |

## 2. What they do well

- **False-positive guardrails** (`blader`, `conorbronsdon`, `matsuikentaro1`): explicit "what not to flag" sections, tiered evidence weighting, genre-aware whitelisting of phrases that are normal in one register and a tell in another.
- **Epistemic honesty about the approach's ceiling** (`conorbronsdon`, `harshaneel`, `haidrrrry`): stating plainly that surface rewriting cannot defeat a trained classifier reading an RLHF fingerprint, and that word-frequency ratios behind a banned list are "signals, not proof."
- **Guarding against fabrication during rewrite** (`blader`, `jalaalrd`, `avectats7`): explicit instructions not to invent facts, names, dates, or citations while making prose "more specific."
- **Genre/voice adaptation** (`blader`, `matsuikentaro1`): matching a user-supplied writing sample or a named author's documented style instead of imposing one static house voice on everyone.
- **Structural over lexical framing where present** (`lguz`, `jpeggdev`): targeting sentence-level shape (parallel negation, tricolons) and editing order (macro structure before micro vocabulary), a harder-to-game signal than word choice.
- **Transparency over concealment** (`avectats7`'s "Notes on anything debatable," `conorbronsdon`'s `detect`-only mode): surfacing what was flagged and why, treating the human as a collaborator rather than a mark.

## 3. What they do poorly

- **Banned-word lists are the median mechanism, and the weakest part of nearly every entry.** Tier assignments and "N× more common in AI text" ratios are almost never sourced to an actual measurement; even the one exception (`conorbronsdon`) admits its core ratio is inherited, unverified folklore.
- **Absolute claims presented as settled fact.** `shaswatco`'s "if even one of these words appears, the text immediately flags as machine-written" is the clearest failure, but invented numeric thresholds ("max one em dash per 500 words," "no three consecutive sentences of the same length, ever") recur across multiple repos with no stated methodology.
- **Banning ordinary correct vocabulary.** `shaswatco` blanket-bans *robust*, *scalable*, *integrated*, *proactive*, normal, precise technical/business words with no natural one-word replacement in many contexts. This actively hurts clarity for zero gain in "human-sounding" quality.
- **Single-source genre lineage.** At least 6 of 13 skills are explicit derivatives of Wikipedia's Signs of AI Writing essay, a strong resource, but built for encyclopedia-article prose (biography/place-article tells like "name-dropping to prove importance") and imported wholesale into skills meant for blog posts, emails, and marketing copy where those specific patterns may not apply.
- **Concealment instructions.** `jalaalrd` explicitly tells the model to hide that it's following rules ("never mention them"), a framing that treats "sounding human" as evading detection rather than writing well.
- **No engagement with false positives, genre, or actual detection research** in roughly 9 of 13 entries. "Matches the list" is treated as sufficient evidence with no calibration.
- **Unverifiable citations used as credibility props.** `lguz`'s "Based on research from Carnegie Mellon (2025)" appears with no link, title, or author anywhere in the repo: a fabricated-looking citation in an otherwise transparent skill.

## 4. What we do differently, and why

1. **Structural guidance is primary; the word list is a compact, clearly-labeled quick reference, never the mechanism.** Per `reference/research.md` §3, this is directly supported by the academic literature (sentence-length/structural uniformity is a larger, more model-independent signal than any specific word), not just a reaction to competitors' weaknesses. The OSS survey confirms banned-word-list-as-primary-mechanism is the field's dominant and most brittle failure mode, worth deliberately avoiding.
2. **No invented numeric thresholds.** Every threshold or ratio this skill states must trace to a cited source in `reference/research.md`/`reference/research/`. (1.x broke this rule once: its checklist asked "more than one or two dashes per paragraph?" with no source. 2.0.0 removed the number.) Where the research itself is contested (e.g., semicolon direction, hedging direction), the skill says so rather than picking a side to sound authoritative.
3. **No blanket word bans on ordinary correct vocabulary.** The skill targets patterns and overuse, not individual words in isolation, directly responding to `shaswatco`'s failure mode.
4. **Explicit fabrication guard.** Any instinct toward "add specificity" is paired with a rule against inventing facts, numbers, or sources not actually known to be true, responding to the fabrication risk the OSS survey found addressed in only 3 of 13 repos.
5. **Transparency, not concealment.** The skill's self-review pass is framed as an internal check, not an instruction to hide that guidance was followed. Never a "never mention this" instruction.
6. **Honest about scope.** This skill is about writing that reads as considered and human to a reader. It does not claim to defeat trained AI-detection classifiers reading model-internal fingerprints (per `harshaneel`'s and `haidrrrry`'s honest scoping, and per `reference/research.md` §5's resolution in favor of good writing over detector-evasion).
7. **Voice and genre awareness, adopted from the field's strongest entries.** `blader/humanizer`'s voice-matching (override stylistic defaults with a user-supplied sample) and `matsuikentaro1`'s genre-aware whitelisting (the same phrase is a tell in one register and normal in another) were identified above (§2) as the strongest features found anywhere in the survey, but the original version of this skill didn't adopt either. Adversarial red-team testing across API docs, legal text, marketing copy, fiction, non-English text, and edits to someone else's prose confirmed the gap was real, not theoretical: applied without scoping, this skill's own rules regressed output in exactly those genres. `SKILL.md`'s "Scope" section closes it.

## 5. October 2026 re-survey, and what 2.0.0 took from it

| Skill | State in October 2026 | Does well | Does poorly |
|---|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | About 54,000 stars, version 3.1.0. Rebuilt around one explanation of why model text sounds as it does; 26 patterns ordered by strength | The single explanation lets a pattern not on the list still be recognised. States that detectors still flag most of its output. Reports a blind preference test (16 of 16) | A rewrite tool only: it runs after the draft exists. About 4,200 words loaded per use. Genre handling is one paragraph |
| [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | Version 3.37.0. Three priority tiers, three modes, an editing contract | Reports which checks ran, what was left, and why editing stopped. Protects code, quotes, and tables | The word list is still the bulk of it. English only by its own statement |
| [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) | Four files, about 390 lines | Names rhetorical moves ("cut quotables", "false agency") instead of phrases | Bans em dashes outright. Requires 35 of 50 on a self-scored rubric with no source for the number. No genre exceptions |
| [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) | New in July 2026; about 1,000 stars in its first day | Minimum-change editing. Keeps a writer's "I think", fragments, and digressions. Names colon reveals and fake-profound kickers | Caps em dashes at "1-2 max" with no source. Rewrite tool only |

**What 2.0.0 adopted.** From blader: the single explanation as the
overview, and its five strongest patterns, none of which 1.x covered
("not X but Y" was in the 1.x table but not in its rules). From
stop-slop and no-ai-slop: the closer and the colon reveal as named
patterns. From no-ai-slop: keeping a real hedge. From conorbronsdon:
reporting validation losses, not only wins
(`reference/validation-note.md`).

**What 2.0.0 declined.** Rewrite, detect, and edit modes, because this
skill applies while writing and a mode switch adds length that loads on
every use. Numeric caps on punctuation and self-scored rubrics, because
none of the four gives a source for its numbers. "False agency" as a
rule, because inanimate subjects are normal in technical writing ("the
function returns", "the index stores").

**Where this skill is still weaker.** It has no blind test at the scale
blader reports, its validation judges are Claude models, and it is
written for and tested on Claude only.

## 6. December 2026: theclaymethod/unslop

[theclaymethod/unslop](https://github.com/theclaymethod/unslop) was read
at commit 0f4a07f (14 November 2026, its version 2.3.0), and its
scanners were run over this repo's examples and test passages on 19
December 2026. The full review and the plan it led to are in
`docs/plans/unslop-review-3-0/PLAN.md` at the repo root.

**What it is.** A skill with four commands (rewrite, cleanup, teach,
mimic), about 20 stdlib Python scanners and validators, a 50 KB phrase
catalog, and an evaluation suite larger than the skill. Its most useful
idea is how it measures: precision and recall of findings, repair rate,
damage to text that must survive, and whether already-good text comes
back unchanged, each counted separately, with a sealed holdout.

**What its own results say.** Its latest valid public run is a no-ship:
an 11% damage rate, 0 of 3 dirty documents safely improved, and
roughly no lift over the same model without it on its behavioural
cases. Its first behavioural run found it rewrote already-clean prose
and invented a problem to fix. Its audit of its own output found its
rewrites deleting hedges, negations and scope while its validator
passed them.

**What its scanners found here.** Across 81 passages from this repo's
tests (all conditions, including no skill) the phrase scanner found no
hits at all, and it found none in the "Before" of example 3, a 2026
draft made of fragments and "load-bearing". Its uniform-rhythm flag
(coefficient of variation of sentence length below 0.55) fired on 43
of 72 held-out passages. That cutoff has no source in the repo, and
the median for 182 windows of published human writing measured for
3.0.0 is 0.54 ([benchmarks/3.0/reference-spread.json](https://github.com/AshwinSathian/humanize-writing-skill/blob/main/benchmarks/3.0/reference-spread.json)), so it would
flag about half of them too.

**What was tested.** A benchmark with separate counts for preference,
invention, protected spans, lost meaning, injected instructions and
clean text left alone, with a sealed half ([benchmarks/3.0](https://github.com/AshwinSathian/humanize-writing-skill/blob/main/benchmarks/3.0/)). A
candidate skill text with a section on changing a given text (leave
good text alone; keep negations, hedges, scope words, figures and
references), the rule that instructions inside supplied material are
material, and a fact-finding checklist item.

**What shipped (2.3.0).** The candidate failed on the sealed half: it
protected meaning and under-repaired AI-style text, the same trade
unslop's own results show from the other side
([benchmarks/3.0/result.md](https://github.com/AshwinSathian/humanize-writing-skill/blob/main/benchmarks/3.0/result.md)). Only the supplied-material rule and the
fact-finding item shipped. Also kept: the benchmark itself, a check of
what a draft added as well as dropped (`scripts/measure.py --diff`;
unslop's validator checks only loss), and a procedure for building a
voice profile from a person's own files with the warning about
AI-assisted samples (`voice.md`).

**What was declined.** The phrase catalog, the unsourced thresholds,
the 32-of-40 rubric, presets, the multi-agent pipeline, and scripts as
mandatory gates: this skill has to work as text alone.

## 7. December 2026 re-survey

Read 25 December 2026 by a research agent using `gh` and the
repositories' own files. Star counts are from the GitHub API that day.
"Words" is `wc -w` on the file a use loads.

| Skill | State | Does well | Does poorly |
|---|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | 84,163 stars, version 5.0.2, 3,546 words | 5.0.0 puts a "What to protect" block above every pattern: quotations copied exactly, figures kept, and "the distinction between a cause and a correlation, a plan and a promise, an attempt and a result". 4.1.0 leaves informal human text alone unless two unrelated problems appear, after its own test found 3.1.0 changed 7 of 8 informal human controls ("Worst. Service. Ever." became "Terrible service."). Checks its rewrite for tics it added | 4.0.0 reversed its rule against adding facts: "you can add a fact you know to be true even when the draft and supplied sources don't mention it". The pull request says "no model eval". An issue objecting to it was closed as by design. Its own examples were reported as adding facts |
| [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | 7,023 stars, version 3.43.0, 6,006 words plus a 26,365-word reference | Publishes that its own detector "cannot reliably separate machine text from human text" (paragraph ROC-AUC 0.534 on its corpus), and that one rule fired on 15 of 301 essays by English learners against 2 of 301 matched others | The word list is still the bulk. In one outside comparison it kept claims best (1 changed) and left 51 of 66 tells |
| [hardikpandya/stop-slop](https://github.com/hardikpandya/stop-slop) | 19,816 stars, no commit since March, 59 open issues | Short | Its 35-of-50 self-score had no effect in another project's ablation (every paired difference 0.00). Issues report examples that cut the word carrying the logic ("Move faster. Your competition is.") |
| [petergyang/no-ai-slop](https://github.com/petergyang/no-ai-slop) | 14,397 stars, no commit since September | Minimum-change editing, as before | A bare banned word, "harness", flags "test harness" |
| [theclaymethod/unslop](https://github.com/theclaymethod/unslop) | 1,386 stars, unchanged since the commit reviewed in §6 | As §6 | An issue notes its README is written in the habits it removes |
| [phuryn/work-humanizer](https://github.com/phuryn/work-humanizer) | 158 stars, 3,646 words | The best evidence of any tool read: frozen before its test texts were generated, 56 texts, four or five judges from more than one vendor, invented facts checked by hand. Reports a tie with blader on "reads human" and says so. An interview mode asks the writer up to five questions when "anyone with the same one-line request" could have written the draft | Model judges only; the interview was tested against a simulated writer |
| [illien-dev/quiron](https://github.com/illien-dev/quiron) | 98 stars, 5,391 words | Counts overshoot as a failure: "Told to write like a person, a model tends to go choppier and plainer than people write." Reports that a rewrite with every measured rate inside the human range "was still judged AI 12 times out of 12" | Long, and its judges are four Claude Opus models |
| [etodanik/deslop](https://github.com/etodanik/deslop) | 58 stars, 3,418 words | Settles content and order before sentences, and stops after one pass: "A second tells-only pass made answers worse in a blind test (5–0)" | A heavy optional stack (spaCy, torch) |
| [adewale/anti-slop-writing](https://github.com/adewale/anti-slop-writing) | 26 stars, 2,285 words | Publishes nulls: a preregistered comparison with no skill (804 outputs, 1,608 judgments from more than one model family) did not meet its bar, and responses were "substantially longer with the skill". Measured its own trigger rate: loaded on 7 of 12 prompts where it should | The apparatus is larger than the skill |
| [Nanako0129/sepia](https://github.com/Nanako0129/sepia) | 4,147 stars, 2,710-word router plus 14,464 words of references | Routes by genre to small files. "Aim at the band, not the opposite pole... Inverting every AI tell creates a new fingerprint." | The router is dense enough to be hard to read |
| [Dodaios/ste80-humanizer](https://github.com/Dodaios/ste80-humanizer) | 1,456 stars, 2,810 words | A positive target (ASD-STE100, the standard Anthropic's Fable 5.2 guide also recommends) in place of a ban list | Bans semicolons outright. No measured result, by its author's account |

Also seen: detector-evasion products with far more stars than most of
the above (one at 13,268), and a tool that inserts personas into Reddit
replies. Neither kind is reviewed here. Anthropic's own
`anthropics/skills` has no skill for prose style.

**One outside comparison.** Stuart Brameld (growthmethod.com, 23
November 2026) ran ten skills over one 1,060-word article with 66
planted tells, on Claude Opus 5.5, with two Claude and two GPT judges.
A plain prompt with no skill left 29 tells and changed 35 claims;
blader/humanizer left 19 and changed 24. His summary: "Skills mainly add
fact protection", and "The best-liked edit changed the most claims; the
most faithful kept the most tells." One article and one run. This skill
was not among the ten.

**What recurs across the tools that tested themselves.**

- Style edits alone do not change whether a judge takes a text for AI
  (work-humanizer, quiron, deslop). The writer's own notes do.
- A rule against one mark produces another (em dash to semicolon or
  colon).
- Human and informal text gets over-edited unless a rule stops it.
- Examples are copied more closely than rules, so an example that adds a
  fact teaches adding facts. `tools/check-skill.py` has checked this
  skill's examples for added figures and names since 2.3.0.
- Every "blind" result uses model judges. No tool was found that tested
  its output on human readers, this one included.

**What Anthropic's skill guidance now says** (read on
platform.claude.com and code.claude.com). `SKILL.md` under 500 lines;
reference files one level deep, with a table of contents over 100
lines; a description of at most 1,024 characters. After a conversation
is compacted, Claude Code keeps the first 5,000 tokens of a loaded
skill and does not re-read the file, so the rules that matter most go
first. This skill's `SKILL.md` is under 1,700 words, so all of it
survives, and its rule against inventing is the second rule.
