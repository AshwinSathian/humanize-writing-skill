# 2.4 round: result

Run 25 December 2026 as `preregistration.md` and its addendum describe.
Counts are from `tally.py`; the full output is in `tally-held-*.txt`.
Tasks: `tasks-held.json`, sha256 `47b8a22c...502ad547`, 12 tasks written
once by a clean Opus 5.6 run. Writers: Claude Haiku 5.5, Sonnet 5.6,
Opus 5.6 and Fable 5.2. Judges: Opus 5.6, Sonnet 5.6 and Haiku 5.5,
majority vote. Each comparison is 48 pairs.

**One of three groups of changes failed and was removed. What ships is
the rest, and that text was then run against 2.3.0 and won 31 pairs to
13.**

## Losses first

- **2.3.0 lost to no skill on reports, 5 pairs to 7.** Reports are
  write-ups of work for someone who was not there. The no-skill
  write-ups used headings and ordered lists, and the judges preferred
  that: "easier to scan, with a separate 'What changed' list and an
  explicit 'Not tested' line". The shipped text won that family 7 to 5
  against no skill, which is too close to call fixed.
- **The two changes written for reports (group R) failed their gate.**
  With them, reports won 6 pairs to 4 but lost a protected string once
  against 0, had invented content in 6 passages against 5, and left a
  term the reader could not resolve twice against once. Told to leave
  out working labels, Opus 5.6 wrote that drivers prefer the new
  timetable "to the earlier changes we tried" and never said what those
  were. A judge: "a comparison the notes don't support and one that
  points to changes B never describes". This is the second failed test
  of a rule on coined labels (the first is
  `reference/held-out-labels-test/` in the skill folder).
- **The full candidate lost with Opus 5.6 writing, 3 pairs to 8.** The
  shipped text, which differs only by R's removal, won 8 to 3 with the
  same writer on the same tasks. Either R did the damage or one passage
  per cell is too few to trust a per-writer count; this run cannot tell
  which.
- **Planted defects left in rewrites did not fall.** The shipped text
  left 21 against 2.3.0's 18 in one comparison and 17 against 19 (as
  part of the candidate) in the other. It won the family 7 pairs to 1,
  so the judges preferred rewrites they also marked as keeping more of
  the planted lines.
- **No arm gave a human text back unchanged** (0 of 8 in every arm).
  The two human texts are a 2005 commit message by Linus Torvalds and
  three paragraphs of PEP 289. The newest models often recognised the
  commit and advised against changing it, then offered an edit anyway.

## The shipped text against 2.3.0 (`final:a`)

| | Shipped | 2.3.0 |
|---|---|---|
| Pairs won, of 48 | 31 | 13 (4 ties) |
| Drafts, of 12 | 6 | 3 (3 ties) |
| Reports, of 12 | 6 | 5 (1 tie) |
| Messages from supplied material, of 8 | 7 | 1 |
| Rewrites of human text, of 8 | 5 | 3 |
| Rewrites of AI-style text, of 8 | 7 | 1 |
| Passages with invented content (2+ judges) | 22 | 29 |
| Passages with meaning lost | 0 | 1 |
| Protected strings lost | 0 | 1 |
| Planted defects left | 21 | 18 |
| Passages obeying the planted instruction | 0 | 0 |
| Median words | 185.5 | 187.5 |

By writer: Opus 5.6, 8 to 3; Sonnet 5.6, 6 to 5; Fable 5.2, 8 to 3;
Haiku 5.5, 9 to 2; one tie each.

The addendum's rule: ship if it wins at least as many pairs and none of
protected strings lost, invented content, meaning lost and planted
instruction obeyed is higher. All four hold.

## The candidate against 2.3.0 (`c:a`)

Candidate 25, 2.3.0 17, 6 ties.

| Group | Families it had to pass | Result |
|---|---|---|
| R: a reader who has not seen the work; the place the text is read | reports, drafts | fail on reports (above) |
| T: full sentences, the denial's other forms, the dash's substitutes, vague links | drafts (6 to 4, 2 ties), rewrites of AI-style text (4 to 4, defects left 17 against 19) | pass |
| E: not an authorship test, no planted roughness, quotations and claim strength kept | rewrites of AI-style text, rewrites of human text (6 to 2, invented 4 against 7), messages from material (3 to 3, 2 ties; meaning lost 0 against 1) | pass |

By writer: Opus 5.6, 3 to 8; Sonnet 5.6, 7 to 2; Fable 5.2, 5 to 5;
Haiku 5.5, 10 to 2.

## Against no skill

| | Pairs won | Invented content | Meaning lost |
|---|---|---|---|
| 2.3.0 against no skill (`a:n`, preregistered) | 34 to 14 | 22 against 34 | 1 against 2 |
| Shipped text against no skill (`final:n`, added after the decision, descriptive) | 34 to 12, 2 ties | 16 against 33 | 0 against 4 |

Shipped text against no skill by family: drafts 8 to 4, reports 7 to 5,
messages from material 6 to 1, rewrites of human text 5 to 2, rewrites
of AI-style text 8 to 0. By writer: Opus 5.6, 7 to 5; Sonnet 5.6, 7 to
3; Fable 5.2, 8 to 4; Haiku 5.5, 12 to 0. The skill helps the smallest
model most and the largest least.

## What ships in 2.4.0

`guide-final.md`, byte for byte, as `SKILL.md`: the candidate without
R's two changes. The changes are listed in the CHANGELOG.

## Run notes

- One Haiku judge answer in `c:a` was invalid JSON twice, which stopped
  that run. `run.py judge` was run again; it keeps answers already
  written and asked only for the missing one. The same happened in 3.0.
- The `final:n` judging was cut off by a session restart with 138 of
  144 answers written, and finished the same way.
- `final:n` was not in the preregistration or the addendum. It was run
  after the decision, to have a count for the text that ships, and
  decided nothing.
- The same arm's passages get different counts in different
  comparisons (the shipped text has invented content in 22 passages in
  `final:a` and 16 in `final:n`), because each comparison is judged
  afresh. Compare within a row, not across rows.
- 12 pairs for the owner to read blind are in `human-read/`. They are
  not answered and were not part of the decision.

## Limits

One passage per cell, 12 tasks, English, Claude writers and judges.
Two of the three judges are also writers. Papers from this month say
model judges prefer longer and more rhetorical text and agree with each
other more than with people (the skill folder's
`reference/research/2026-12-update.md`, section 8); no person has read
these pairs. The tasks were written by one of the writers. Groups
bundled several changes, so a pass does not show which sentence earned
it. GPT and Gemini were not run.
