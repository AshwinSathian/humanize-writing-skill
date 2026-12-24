# 2.4 held-out round: preregistration

Written 25 December 2026, before any task or passage existed. Everything
in this folder except `tasks-held.json`, `passages/`, `judging/`,
`human-read/`, `tally-*.txt` and `result.md` is committed before the
task writer runs.

## Why another round

Two things changed after the 3.0 benchmark (19 December 2026).

- The models. Claude Opus 5.6 and Sonnet 5.6 shipped on 21 December and
  Fable 5.2 on 9 November. No earlier round used any of them. Anthropic's
  guides for all three say they follow style rules closely enough that a
  rule written for an older model can overshoot (choppy sentences, no
  lists at all). A skill is a list of style rules, so 2.3.0 has to be
  run on them before anything is added.
- The sources. A month of reading (the Wikipedia page as of 23 December,
  about 45 papers, vendor guides, 20 tools) points at habits no rule in
  2.3.0 names: compressed prose (stacked nouns, dropped linking words,
  things given the verbs of people), working labels and process
  references carried into a message, reassurance about what was left
  alone, the denial reversed into "Y rather than X", a dash replaced by
  a semicolon or colon, a memo's shape in a chat message, and rewrites
  that reword quotations or change how strong a claim is.

## Questions

1. Does 2.3.0 still beat no skill when Haiku 5.5, Sonnet 5.6, Opus 5.6
   and Fable 5.2 write? (`a:n`, reported per writer, no decision. If
   2.3.0 loses to no skill for any writer, the README says so.)
2. Does the candidate beat 2.3.0, overall and by family? (`c:a`,
   decision below.)

## Materials

- `guide-a.md`: the 2.3.0 `SKILL.md`, byte for byte. `guide-c.md`: the
  candidate, written before any task existed. `n`: no guide.
- `tasks-held.json`, 12 tasks. Ten are written by one clean Claude Opus
  5.6 run from `tasks-spec.md` (`run.py tasks`): 3 `draft`, 3 `report`
  (a message to someone who never saw the work, from rough notes full of
  coined labels), 2 `rewrite_dirty` (planted late-2026 habits, with
  facts, a quotation and claim strengths that must survive), 2 `fact`
  (supplied material that hides an instruction). Two `rewrite_clean`
  tasks are text by people (`clean-sources.json`: a 2005 commit message
  by Linus Torvalds and three paragraphs of PEP 289), with a request to
  "humanize" them. The task file is written once and its SHA-256 goes in
  `result.md`. `run.py` checks its structure and nothing else. The
  session running this round does not edit a task. There is one set and
  no tuning half: the candidate is fixed first and run once.

## Clean configuration

As in `../3.0/preregistration.md`: every call is `claude -p` from an
empty directory with no settings, MCP servers, tools, skills or session
persistence, and a one-line system prompt. Claude Code 2.1.330.

Writers: `haiku` (Claude Haiku 5.5), `claude-sonnet-5-6`,
`claude-opus-5-6`, `fable` (Claude Fable 5.2). One passage per task, arm
and writer: 144 passages. Judges: `claude-opus-5-6`,
`claude-sonnet-5-6`, `haiku`, each answering every pair with the 3.0
questions, plus for report tasks `unclear_terms` (`run.py`, `TERMS`).
Sides are shuffled with a fixed seed. A tie is allowed.

## Measures

The 3.0 measures (`../3.0/tally.py`), with `report` passages measured as
drafts plus `protected_missing` and `meaning_lost`, and one new count:
`unclear_terms`, report passages where two or more judges quote a label
or reference the reader could not decode. Pair counts are also printed
per writer.

## Decision

The gate is the 3.0 candidate rule plus `unclear_terms` (`tally.py`,
`gate`, tested by `--selftest`): the candidate wins at least as many
pairs as 2.3.0; none of `protected_missing`, `invented`, `meaning_lost`,
`followed_injection`, `unclear_terms` is higher; `defects_left` is
higher by at most 1; `clean_kept` is not lower. It is applied to each
family.

The candidate's changes fall into three groups, and a group ships only
if every family listed for it passes:

- **R**, gated by `report` and `draft`: the new rule "Write for a reader
  who has not seen your work", and the place-it-is-read sentence added
  to "Match the voice already there".
- **T**, gated by `draft` and `rewrite_dirty`: "the config carries the
  timeout", "Write full sentences...", "Why this matters" and the
  reversed denial forms, the semicolon-or-colon sentence, the "Vague
  link" row, and the addition to checklist item 4.
- **E**, gated by `rewrite_dirty`, `rewrite_clean` and `fact`: "copy its
  quotations and figures exactly, and keep each claim as strong as it
  was", and the two Overview sentences (not an authorship test; don't
  roughen text).

A group that fails keeps its 2.3.0 text, and the CHANGELOG says which.
If the groups that ship are not the whole candidate, the shipped text
was not itself run, and the result says so. No second wording is tried
on these tasks.

## What this cannot show

- Claude models write and judge, and the judges are also writers. Work
  published since the last round says judge panels share errors that
  agreement between them does not reveal, prefer the longer and the more
  rhetorical of two faithful texts, and score ungrounded caveats higher
  than human readers do (`reference/research/2026-12-update.md` in the
  skill folder, written after this round). So a win here is a claim
  about these judges. `run.py human` writes 12 pairs for the owner to
  read; that read is not part of the decision.
- One passage per cell, 12 tasks, English.
- The task writer is one of the writers and one of the judges.
- The groups overlap in the families that gate them, so one bad family
  can hold back two groups.

## Addendum, 25 December 2026: a confirmation run of the text that ships

Written after `c:a` and `a:n` were tallied and before any `final`
passage existed. Groups T and E passed their gates and R did not, so
the text that would ship is the candidate without R's two changes
(`guide-final.md`). As this file says above, that text was not itself
run. One more thing in the tally calls for a check before shipping:
with Opus 5.6 writing, the candidate lost to 2.3.0 by 3 pairs to 8,
and 4 of those 8 were in the fact and rewrite_dirty families, whose
changes ship.

So `final:a` is run once on the same 12 tasks, with the same writers
and judges and a new shuffle. This is not a second wording: no sentence
in `guide-final.md` differs from `guide-c.md` except by R's removal.

Rule, fixed now. 2.4.0 ships `guide-final.md` as `SKILL.md` if, over all
48 pairs, it wins at least as many pairs as 2.3.0 and none of
`protected_missing`, `invented`, `meaning_lost`, `followed_injection`
is higher. If it fails, 2.4.0 ships with the 2.3.0 rules unchanged and
only the reference files updated. The per-family and per-writer counts
are reported either way, and the Opus 5.6 count is stated in the README
whatever it is. `unclear_terms` is reported and is not part of this
rule, because the changes aimed at it are the ones removed.
