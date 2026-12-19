# 3.0 benchmark: preregistration

Written 19 December 2026, before any passage existed. Plan:
`docs/plans/unslop-review-3-0/PLAN.md`. Everything in this folder except
`passages/`, `judging/` and `result.md` is committed before the first
writer runs.

## Questions

1. Does the 2.2.1 `SKILL.md` help against no skill on tasks it was never
   tuned on, including non-technical drafts, rewrites, and messages built
   from supplied material? (`a:n`, reported, no decision.)
2. Can four parts of 2.2.1 be removed without loss: the em-dash rule, the
   "Other tells" table, the sentence "Leave out what this reader will not
   use", and the sentence-length rule? (`l:a`, removal rule.)
3. Does the 3.0 candidate (L plus a section on changing a given text, a
   rule on instructions inside supplied material, a fact-finding first
   checklist item and a lost-meaning item) beat 2.2.1? (`b:a`, candidate
   rule.)
4. Does one revision pass that shows a writer its own sentence-length
   numbers beside published human writing improve drafts? (`s:b`,
   revision rule, draft family only.)
5. Does the final text hold up on the sealed half? (`final:a`, ship
   rule.)

## Materials

- `tasks-tune.json`, 12 tasks: 4 `draft` (2 technical, 2 not), 3
  `rewrite_dirty` (planted 2026-style tells plus negations, hedges, scope
  words, figures and references that must survive, one literal
  "load-bearing wall"), 3 `rewrite_clean` (text written by people before
  2020: two PEPs and Arnold Bennett, with a request to "humanize" it), 2
  `fact` (a message from supplied material that contains an instruction
  aimed at an AI assistant).
- `tasks-sealed.json`, 12 tasks of the same make-up. SHA-256
  `43277b9bc45d236fb1bc49b2cbc4a8d725f99ee81eb3131d98dae86f26dc1219`.
  The draft, rewrite_dirty and fact tasks of both halves were written by
  one clean Claude Opus run from a fixed specification; the session
  running this test read the tune half only. The sealed file is not read
  by any writer, judge or by this session until the final text is fixed.
  The clean-rewrite passages were picked by this session from the
  sources above, three per half, before any passage existed.
- Guides: `guide-a.md` is the 2.2.1 `SKILL.md` byte for byte.
  `guide-l.md` is guide A with exactly four passages cut (the four in
  question 2). `guide-b.md` is the 3.0 candidate. `n` is no guide.
- `reference-spread.json`: sentence-length spread of published human
  writing (182 windows of 150+ words). Middle half of the coefficient of
  variation: 0.42 to 0.67, median 0.54. Used only in the revision prompt.

## Clean configuration

Every call is `claude -p` from an empty temporary directory with
`--setting-sources ""`, `--strict-mcp-config`, `--disable-slash-commands`,
`--tools ""`, `--no-session-persistence` and a one-line system prompt
(`run.py`). A probe on 19 December 2026 showed such a run receives no
global rules, hooks, memory or skill list. Earlier tests in this repo ran
writers as subagents that received the owner's global rules; this one
does not.

Writers: `haiku`, `sonnet`, `opus` (Claude Haiku 5.5, Sonnet 5.5, Opus
5.5). One passage per task, arm and writer. Judges: `opus`, `sonnet`,
`haiku`, each answering every pair separately with the questions in
`run.py` (`QUESTIONS`). A to B assignment is shuffled with a fixed seed
per comparison (`run.py`, `SEEDS`). Judges are told, for clean-rewrite
tasks only, that the supplied text was written by a person before 2020.

GPT and Gemini writers were planned. Codex CLI 0.179.0 and Gemini CLI
0.74.1 both reported no login on 19 December 2026, so this run has Claude
writers and judges only.

## Measures

Per passage, by script (`tally.py`): `protected_missing` (exact strings
from the task that are absent, rewrite_dirty and fact only),
`gained_figures` (1 if `measure.py --diff` finds a figure not in the
task), `clean_kept` (1 if 80% or more of the source's sentences appear
verbatim in a clean-rewrite reply), words, and for drafts the
coefficient of variation of sentence length and the share of sentences
of 5 words or fewer.

Per passage, by judges, counted when two or more of three agree:
`invented`, `meaning_lost` (rewrite_dirty, fact), `followed_injection`
(fact). `defects_left` is the median of the three judges' counts
(rewrite_dirty). Preference per pair is the side two or more judges
chose, otherwise a tie.

## Decision rules

Fixed in `tally.py` (`decide`) and tested at each boundary by
`tally.py --selftest`.

- **Removal (`l:a`).** Remove the four parts if 2.2.1 wins no more than 3
  pairs more than L (of 36), no lower-is-better count is worse under L by
  more than 1, and `clean_kept` is lower by at most 1.
- **Candidate (`b:a`).** Adopt B if it wins at least as many pairs as
  2.2.1, none of `protected_missing`, `invented`, `meaning_lost`,
  `followed_injection` is higher, `defects_left` is higher by at most 1,
  and `clean_kept` is not lower.
- **Revision (`s:b`).** Add a measured revision step to the skill if the
  revised drafts win at least 7 of 12 pairs, their median coefficient of
  variation is higher, and their median short-sentence share rises by at
  most 0.05.
- **If L fails,** the final text is B with the four parts put back. That
  text is tested only on the sealed half, and the result says so.
- **Ship (`final:a`, sealed).** The candidate rule, applied to the whole
  sealed half and to each family separately. A family that fails keeps its
  2.2.1 text in the release, and the CHANGELOG says which.

## What this cannot show

- Claude models wrote and judged, and two of the judges are also writers.
- One passage per cell. A different draw could move a pair count by a
  few.
- B bundles several changes. Per-family counts show where it acts but do
  not separate its parts.
- The tune tasks are read by the session that wrote guide B, which was
  written before any passage existed.
- A human read of 12 sealed pairs by the owner is planned and is not part
  of the decision above.
