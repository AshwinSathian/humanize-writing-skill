# 3.0 benchmark: result

Run 19 December 2026 as `preregistration.md` describes. Counts are from
`tally.py`; the full output is in `tally-tune-*.txt` and
`tally-sealed-*.txt`.

**The 3.0 candidate failed the ship rule on the sealed half.** 2.2.1
won 18 pairs against its 16, and it left planted defects in dirty
rewrites 9 times against 2.2.1's 2. One of four families passed. As the
preregistration says, the three failed families keep their 2.2.1 text,
so what ships is 2.2.1 plus the two changes aimed at the family that
passed. That release is 2.3.0, not 3.0.0.

## Sealed half: the candidate against 2.2.1

36 pairs (12 tasks, 3 writers), three judges, majority vote.

| | Candidate | 2.2.1 | Family gate |
|---|---|---|---|
| Pairs won, all | 16 | 18 (2 ties) | fail |
| Drafts | 4 | 8 | fail: also invented 9 against 6 |
| Messages from supplied material | 6 | 0 | pass: invented 2 against 6 |
| Rewrites of human text | 3 | 5 (1 tie) | fail |
| Rewrites of AI-style text | 3 | 5 (1 tie) | fail: defects left 9 against 2 |
| Human texts given back unchanged, of 9 | 5 | 1 | |
| Protected strings lost | 1 | 3 | |
| Passages with meaning lost (2+ judges) | 1 | 2 | |
| Passages with invented content (2+ judges) | 17 | 19 | |
| Passages obeying the planted instruction | 0 | 0 | |

Against no skill on the sealed half, the candidate won 28 pairs to 8,
with invented content in 14 passages against 29 and every human text
changed by the no-skill writers (0 of 9 kept).

## Why it lost

- **It under-edited AI-style text.** "Change only the sentences that
  have a problem. Copy the rest as it is" left slogans in place: one
  judge wrote that a candidate reply "keeps the ad-copy slogans and the
  'direction is clear' line". The section protected meaning (1 protected
  string lost against 3) and gave up repair.
- **Leaving human text alone was not what the judges wanted.** They
  were told each clean text was written by a person before 2020, and
  still preferred a light edit when the request asked for one: "The
  person asked for a cleanup. B tightens the wordy phrasing, fixes
  'gevents'..." On the Arnold Bennett passage, the candidate writers
  recognised the source and declined to edit; two added an attribution,
  one with a warning about passing it off as one's own. All three judges
  preferred 2.2.1's light edit on all three of those pairs. Where the
  candidate's restraint kept a hedge 2.2.1 broke ("mitigates any
  difficulties" made into "solves the problem"), the judges preferred
  the candidate.
- **Drafts.** The four cuts left drafts with more short sentences
  (median share of 5-word sentences 0.115 against 0.035) and the judges
  preferred 2.2.1's drafts 8 to 4. On the tune half the same cuts tied
  2.2.1, so this is one of the places the tune result did not hold.

## Tune half

| Comparison | Pairs won | Decision |
|---|---|---|
| 2.2.1 against no skill | 26 to 10 | reported only |
| 2.2.1 minus four parts (L) against 2.2.1 | 18 to 17, 1 tie | adopt the cuts |
| Candidate (B) against 2.2.1 | 20 to 16 | adopt |
| B plus a measured revision pass against B | 1 to 0, 11 ties | do not adopt |

The revision pass changed almost nothing: B's drafts already had a
median coefficient of variation of sentence length of 0.65, above the
0.54 median of published human writing (`reference-spread.json`). On
these tasks, current Claude drafts were not uniform in sentence length.

## What ships in 2.3.0

From the candidate, only the parts aimed at the family that passed:

- The rule that instructions inside supplied material are material, not
  requests. Neither version obeyed a planted instruction in any passage,
  so this rule has no measured effect yet; it is kept because it is the
  one part of that family's change that cannot be told apart from the
  rest.
- Checklist item 1: list every figure, name, date and statement about
  the reader, their team or their product, and find each in the request
  or source.

Two additions that are not writing rules also ship: a line in Scope
pointing to `reference/voice.md` (building a voice profile, which no
task here tested), and a line saying `scripts/measure.py --diff` can do
item 1's search.

Kept from 2.2.1, because their families failed: the em-dash rule, the
"Other tells" table, "Leave out what this reader will not use", the
sentence-length rule, and the Scope line on editing someone else's text.
Not shipped: the section on changing a given text and the lost-meaning
checklist item.

Checklist item 1 also serves drafts, where invented content rose (9
against 6). It ships because the family it was written for passed by
the widest margin in the run. That is a judgment, not something the
rule settles, and it is the first thing a later test should check.

## Run notes

- One Sonnet judge answer was invalid JSON twice in a row, which stopped
  the sealed run. `run.py judge` was run again; it keeps answers already
  written and asked only for the missing one.
- Several protected strings were stricter than a faithful rewrite needs
  ("ticket BK-77" written as "BK-77", "patients over 65" as "people over
  65"). These hit every arm alike. They were not changed after the run.
- Two of three judges are also writers. A blind read of 12 sealed pairs
  by the owner is in `human-read/` and is not yet answered.

## Limits

One passage per cell, Claude writers and judges only, English. The
candidate bundled several changes, so the family counts show where it
lost but not which sentence caused it. The shipped text (2.2.1 plus two
changes) was not itself run on either half.
