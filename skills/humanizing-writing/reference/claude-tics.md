# Current Claude Habits

Compiled October 2026 from reports about Claude Opus 5 and Claude Fable
5.1. Revised 25 November 2026 against Graphite's Opus 5.5 report, and
25 December 2026 against Anthropic's guides to Fable 5.2, Opus 5.6,
Sonnet 5.6 and Haiku 5.5, Graphite's data files of 21 October, and
Clark et al. Nothing here was measured for this repository.

**No third party has measured Fable 5.2 (9 November 2026), Opus 5.6 or
Sonnet 5.6 (both 21 December 2026).** For those models this file has
only what Anthropic says about them. The measured rows stop at Opus
5.5.
This file dates faster than anything else in the repo. Graphite found
that 55% to 72% of the tells it measured differ between a family's two
latest versions. Re-check this file after each Claude model release and
delete entries that no longer show up. Habits of other vendors' models:
`reference/gpt-tics.md`, `reference/gemini-tics.md`.

Each entry below is an instance of a rule already in `SKILL.md`, named in the third column by its opening words. Nothing
here is a banned word: "load-bearing" is the right term for a wall.

## Evidence tiers used here

Strongest first:

- **Measured, third party**: a published corpus comparison. Here that is
  Graphite's two reports (16 September and 1 October 2026), read in
  full: 10,000 web articles from Common Crawl published before
  30 November 2022, and the same topics written by each model. Also
  *The Economist*'s study (30 July 2026), read through secondary
  sources because it is paywalled; it does not say which Claude version
  it tested.
  Graphite's report of 21 October 2026 adds data files with every
  model's rate for each phrase; figures cited to that date are this
  repository's division of the model's rate by the human rate. Also
  Clark, Martin and Mahowald (arXiv 2610.29162, October 2026), 14 models
  against genre-matched human text, abstract read.
- **Vendor documentation**: Anthropic's own prompting guides. The vendor
  is describing its own model, but the statements are unmeasured and
  compare the model with its predecessor, not with human writers. Where
  a guide gives a prompt to fix a habit, the habit is inferred from the
  fix, and the row says so.
- **Community report**: two blog posts summarizing forum threads. The
  threads themselves were not read. None of it is measured, and one
  widely shared post can make a habit look more common than it is.

Every Graphite figure says what it is compared with. Some of its tables
compare Opus 5.5 with Opus 5 or with GPT-6 Astra, not with human
writers.

## Habits

| Habit | Example | Rule in `SKILL.md` | Evidence |
|---|---|---|---|
| Compressed prose: stacked nouns, dropped "that" and "which", things given the verbs of people (Opus 5.5, Fable 5 and seven other models) | "is_file() swallows that and returns False"; "reader-patience budget" | Let sentence length follow the content ("Write full sentences"); Replace a figure of speech with the fact it stands for | Measured, third party: Clark et al. (Oct 2026): "all nine frontier and near-frontier models use more inanimate subjects with animate verbs and more low-frequency n-grams" than human writing, "and most also use longer dependencies, more stacked nouns, and more reduced object relatives in conversation". No comprehension test was run. Wikipedia talk-page editors describe the same in Claude text ("The variable carries the information"), unmeasured |
| Dense final reports: long sentences joined by semicolons, terms coined during the work, references that only make sense later (Fable 5.2) | n/a | Lead with what the reader came for; Let sentence length follow the content | Vendor documentation: Anthropic, "Prompting Claude Fable 5.2". Inferred from the fix: its suggested prompt asks for "clear, understandable full sentences" and says "Do not use a term or abbreviation that you made up during the work", and Anthropic reports it "made final reports less dense and reduced the number of semicolons". A rule on coined terms was tested here twice and not adopted (`reference/held-out-labels-test/result.md`, and the 2.4.0 entry in the CHANGELOG) |
| Terse to the point of leaving things out (Opus 5.6) | n/a | Lead with what the reader came for. Its second sentence, "Leave out what this reader will not use", can make this worse; if a long piece from Opus 5.6 is missing points, ask for them | Vendor documentation: Anthropic, "Prompting Claude Opus 5.6": the model "writes more concisely than Claude Opus 5.5. In rare cases, its writing is too terse for detailed work such as legal review." |
| Reports that leave out what failed or was not checked (Sonnet 5.6) | n/a | Make claims specific and checkable ("If you don't know, say so") | Vendor documentation: Anthropic, "Prompting Claude Sonnet 5.6": the model "sometimes leaves out important details when it reports on its work" |
| Bold lead-in on every list item, and a list that brings headers and length with it (Sonnet 5.6; Opus 5.5) | n/a | Let structure follow the content | Vendor documentation: the published claude.ai system prompt for Sonnet 5.6 (21 Dec 2026) tells it to write "list items as plain sentences without bold lead-ins" and not to "treat using a list as a reason to add headers or length". Community report: Jim Bennett (30 Sep 2026) counted about 2.5 times as many bold lead-in bullets in Opus 5.5 posts as in Opus 5 posts, 80 posts, his own labels |
| Following a style rule past its purpose (Fable 5.2, Sonnet 5.6) | choppy sentences under a word limit; no lists at all under a rule against Markdown | Let structure follow the content; the Scope section | Vendor documentation: Anthropic, "Prompting Claude Fable 5.2" ("a hard limit ... can make its prose choppy") and "Prompting Claude Sonnet 5.6" ("the model almost never used a list unless the user asked for one"). This is a reason `SKILL.md` gives no limits and says when a list fits |
| Announcing that something matters instead of showing it (Opus 5.5) | "this matters", "why X matters" | Stop when the content stops ("Don't announce a point before making it") | Measured, third party: Graphite (1 Oct 2026), "this matters" at 116x and "why _ matters" at 92x the human rate |
| Significance by comparison (Opus 5.5) | "is more than a _, it", "rather than simply" | Deny X only when this reader is likely to believe X | Measured, third party: Graphite (1 Oct 2026), 98x and 32x the human rate |
| Evaluative adjectives (Opus 5.5) | "dependable", "steady", "thoughtful", "meaningful" | Make claims specific and checkable | Measured, third party: Graphite (1 Oct 2026), 23x, 11x, 9x and 8x the human rate. "dependable" and "steady" are also on Wikipedia's GPT-6 list (`reference/gpt-tics.md`) |
| Stock forward-looking and additive transitions (Opus 5.5) | "Looking ahead, the", "adds another layer", "what comes next" | Stop when the content stops | Measured, third party: Graphite (1 Oct 2026), 40x, 27x and 24x the human rate |
| Helpfulness phrasing (Opus 5.5) | "is especially helpful", "can help you", "makes it easier" | Make claims specific and checkable | Measured, third party, against Opus 5 only: Graphite (1 Oct 2026), 12x, 8x and 6x the Opus 5 rate. No human ratio published |
| Superlatives (Opus 5.5) | "one of the best _ about", "perhaps the most" | Significance inflation under Other tells | Measured, third party, against GPT-6 Astra only: Graphite (1 Oct 2026), 79x and 29x the Astra rate. No human ratio published |
| Metaphor where a literal phrase exists | "a dial worth turning" for "a parameter worth varying"; "earns its keep" for "still matters" | Replace a figure of speech with the fact it stands for | Vendor documentation: Anthropic, "Prompting Claude Fable 5.1", section "Writing density", which names this "mannered prose". Measured, third party: Graphite's mannered-prose score (scored by Claude Opus 5 as judge, 0 to 100) puts Opus 5.5 at about 1.6 times the human score, down from 16.75 for Opus 5 against a human mean of 6.65 |
| Long replies and documents with filler sections and redundant summaries (Opus 5) | n/a | Say each thing once; Lead with what the reader came for | Vendor documentation: Anthropic, "Prompting Claude Opus 5" |
| Dense prose: longer sentences, fewer paragraph breaks than the previous model (Fable 5.1) | n/a | Let sentence length follow the content (split "and" chains, break paragraphs where the subject changes) | Vendor documentation: Anthropic, "Prompting Claude Fable 5.1", section "Writing density" |
| Long, Latinate, noun-heavy vocabulary | "significant", "increasingly", "methodology" outside technical use | Use the plain verb and the common word | Measured, third party: *The Economist* (30 Jul 2026), which names Gemini and Claude as the strongest cases |
| "Not X but Y" and rule-of-three | n/a | Stop when the content stops; let structure follow the content | Measured, third party: *The Economist* (30 Jul 2026) reports ChatGPT and Claude using these devices most per 1,000 sentences |
| Em dash above the human rate (Opus 5 and earlier) | n/a | Put asides in commas or parentheses | Measured, third party: *The Economist* (30 Jul 2026): of ChatGPT, Claude, Gemini, and Grok, only Claude exceeded the human em-dash rate. Opus 5.5 no longer does this: Graphite (1 Oct 2026) measures 0.015 em dashes per 1,000 words against 2.92 for Opus 5, a 99% drop. Delete this row once no supported model shows it |
| Stock figurative phrases (Opus 5) | "load-bearing", "carries the argument" | Replace a figure of speech with the fact it stands for | Community report (explainx.ai and paddo.dev, summarizing Hacker News and r/ClaudeAI threads from August 2026). Not in Graphite's Opus 5.5 lists |
| Announced candor (Opus 5) | "worth stating plainly", "honestly", "frankly", "is genuinely" | Hedge each uncertain claim once | Community report (same sources). Graphite (1 Oct 2026) measures "is genuinely" at 26 times the Opus 5.5 rate in Opus 5, so this has fallen in 5.5. Graphite's data of 21 Oct 2026 agree: "genuinely" at about 68 times the human rate in Opus 5 and 7 times in Opus 5.5 |
| Fragments for drama (Opus 5) | "Not a detail. A design decision." | Let sentence length follow the content | Community report (same sources). Not in Graphite's Opus 5.5 lists |

Rows about Opus 5 describe a model two versions back. Graphite's data of
21 October 2026 show Opus 5.5 dropped several of them ("the honest"
from about 56 to 13 times the human rate, "quietly" from 33 to 11) and
gained others ("this matters", "dependable"). "Furthermore",
"additionally", "crucial" and "robust" are at or below the human rate
in Opus 5.5; in that data they are Gemini's habits
(`reference/gemini-tics.md`).

Unversioned community reports from December 2026 (one Hacker News
thread) name "the line I keep coming back to", a fondness for "gate",
and "No X. No Y." They are not in the table: Graphite puts "no _ no" at
half the human rate for Opus 5.5 in articles, and nobody has counted
the others.

The semicolon-or-colon pivot ("X in theory; in practice, Y") was listed
here until November 2026 on a single community source. It is removed:
it ran against the measured finding that models use fewer semicolons
than people, and Graphite puts "in practice" at only 7x the human rate
for Opus 5.5.

## What Anthropic's guide says about formatting

The Fable 5.1 guide reports that the model uses bold, headers, and lists
less than earlier models, and advises removing anti-formatting rules
written for older models or replacing them with a rule that says when
formatting is appropriate. That is why `SKILL.md` says when a list or
header is appropriate and does not tell Claude to avoid them.

The fragment habit (reported for Opus 5) and the dense-prose habit
(reported for Fable 5.1) pull in opposite directions and come from
different models. `SKILL.md` covers both with one rule, that sentence
length follows the content, and item 4 of its checklist guards against
fixing one by producing the other.

The Opus 5.5 guide makes the same point about design: a general
instruction to avoid a generic look "mostly swaps one default for
another". Naming specific patterns works better. Item 4 of the
checklist exists for that reason.

## Sources

- Graphite, "AI Tells: Opus 5.5 Update", 1 October 2026.
  <https://graphite.io/research/ai-tells-opus-5-5-update>
- Graphite, "AI Tells", 16 September 2026.
  <https://graphite.io/research/ai-tells>
- Anthropic, "Prompting Claude Fable 5.1", sections "Writing density" and
  "Formatting in chat".
  <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1>
- Anthropic, "Prompting Claude Opus 5" and "Prompting Claude Opus 5.5".
- Anthropic, "Prompting Claude Fable 5.2", "Prompting Claude Opus 5.6",
  "Prompting Claude Sonnet 5.6", read 25 December 2026.
  <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2>
- Anthropic, published system prompts for claude.ai.
  <https://platform.claude.com/docs/en/release-notes/system-prompts/claude-sonnet-5-6>
- Graphite, "AI Tells: Gemini 4 Argon", 21 October 2026, with data files
  for eleven models. <https://graphite.io/research/ai-tells-gemini-4-argon-update>
- Clark, Martin, Mahowald, "Why is AI-generated language so hard to
  understand?", 2026. <https://arxiv.org/abs/2610.29162>
- Jim Bennett, "Anthropic says it fixed Claude's writing. I ran the evals
  to check.", 30 September 2026.
  <https://www.jimbobbennett.dev/blogs/claude-compare/>
- "How to Spot AI Writing," *The Economist*, 30 July 2026. Paywalled; read
  through The Economist's own "Off the Charts" newsletter, Daring
  Fireball's excerpt, and secondary coverage.
  <https://www.economist.com/culture/2026/07/30/how-to-spot-ai-writing>
- "Claude Opus 5 Claudisms: Why It Says 'Load-Bearing'," explainx.ai.
  <https://explainx.ai/blog/claude-opus-5-load-bearing-claudisms-writing-tells-2026>
- Tejas Kumar, "Please Stop the Slop," 10 October 2026, which first
  brought the Graphite figures to this repository.
  <https://tej.as/blog/please-stop-the-slop>
- "A Dial Worth Turning," paddo.dev.
  <https://paddo.dev/blog/a-dial-worth-turning/>
