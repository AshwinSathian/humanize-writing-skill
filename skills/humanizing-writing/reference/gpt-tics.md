# Current GPT Habits

Compiled 25 November 2026 from reports about GPT-6 Astra and GPT-6.2
Astra, and revised 25 December 2026. The current model is GPT-6.3 Astra
(December 2026); no third party has measured it or GPT-6.2, and
OpenAI's guide to 6.3 says nothing about its writing style. Nothing
here was measured for this repository, and the skill's
effect on GPT output has not been tested: every blind round in
`reference/validation-note.md` used Claude writers.
Re-check this file after each OpenAI model release. Graphite found that
only 45% of the tells it measured in GPT-5.6 Sol and GPT-6 Astra were
shared between the two, so an entry here can go stale within one
release.

Each entry is an instance of a rule already in `SKILL.md`, named in the
third column by its opening words. Nothing here is a banned word.

## Evidence tiers used here

Strongest first:

- **Measured, third party**: Graphite's corpus comparisons (16 September
  and 1 October 2026). 10,000 web articles from Common Crawl published
  before 30 November 2022, and the same topics written by each model
  from a summary, with the prompt "Write an online article based on the
  summary provided below". One genre: web articles.
- **Vendor documentation**: OpenAI's guide to GPT-6.2 Astra. Unmeasured,
  and it compares the model with earlier GPT models, not with people.
- **Editor consensus**: Wikipedia's "Signs of AI writing" page, as read
  on 25 November 2026. Compiled by editors from cleanup work, partly
  citing Graphite, and unmeasured where it does not cite.

Every figure says what it is compared with. Some of Graphite's tables
compare one model with another, not with human writers.

## Habits

| Habit | Example | Rule in `SKILL.md` | Evidence |
|---|---|---|---|
| Corrective framing: saying what a thing is not | "not simply", "rather than", "not just" | Deny X only when this reader is likely to believe X | Measured, third party: Graphite (16 Sep 2026), about 12x the human rate for GPT-6 Astra; "not simply" at 157x the human rate. Wikipedia lists "corrective framings" as a sign from mid-2026 on |
| Announcing that something matters | "matters because" | Stop when the content stops ("Don't announce a point before making it") | Measured, third party: Graphite (16 Sep 2026), 357x the human rate for Astra |
| Stacked qualification | "not necessarily", "may provide", "does not establish" | Hedge each uncertain claim once | Measured, third party, against another model only: Graphite gives "not necessarily" at 18x and "may provide" at 36x the Claude Opus 5 rate (16 Sep), and "does not establish" at 275x the Opus 5.5 rate (1 Oct). No human ratio published |
| Working shorthand carried into the answer | step numbers, coined names, abbreviations from the model's own reasoning or tool calls | Lead with what the reader came for; Use the plain verb and the common word | Vendor documentation: OpenAI, GPT-6.2 Astra guide: "During longer tasks, the model can carry shorthand from its reasoning or from other agents into its final answer." No rule in `SKILL.md` names this yet; see `reference/held-out-labels-test/` |
| Stock phrases OpenAI itself lists (GPT-6 Astra) | "Bottom Line:", "it's worth noting", "importantly", "In short:", "The simplest mental model is:", "Question? Answer." | Stop when the content stops; Hedge each uncertain claim once ("Cut fillers") | Vendor documentation: OpenAI, GPT-6 Astra guide, in a prompt it suggests "to reduce jargon and stock phrases" |
| Contrast with an alternative nobody raised, often at the end of a sentence (GPT-6 Astra) | "X, not Y"; "This isn't about X. It's about Y."; "rather than" | Deny X only when this reader is likely to believe X | Vendor documentation: OpenAI, GPT-6 Astra guide: "Do not use contrastive framing such as 'X, not Y' that introduces an unprompted alternative that the user didn't ask about." Measured, third party: Graphite (data of 21 Oct 2026), "rather than" at about 22x the human rate for GPT-6 Astra |
| Saying what will not be done or what stays the same (GPT-6 Astra) | n/a | Lead with what the reader came for ("Leave out what this reader will not use") | Vendor documentation: OpenAI, GPT-6 Astra guide: "State the intended action directly. Avoid adding what you won't do, what will remain unchanged, or how you'll separate or categorize results." Wikipedia reports the same in AI edit summaries ("while preserving the original meaning"). A rule naming this was tested for 2.4.0 and not adopted |
| Invented compound labels and hyphenated compound modifiers (GPT-6 Astra) | "exact-head checks", "editorial-row layouts" | Use the plain verb and the common word; Let sentence length follow the content ("unpack a stack of nouns") | Vendor documentation: OpenAI, GPT-6 Astra guide |
| Lists, tables and Markdown by default (GPT-6 Astra) | n/a | Let structure follow the content | Vendor documentation: OpenAI, GPT-6 Astra guide: the model "tends to use lists, tables and Markdown to make responses scannable" |
| Evaluative vocabulary (GPT-6 Astra) | "dependable", "depends on" | Make claims specific and checkable | Measured, third party: Graphite (data of 21 Oct 2026), "dependable" at about 59x and "depends on" at about 11x the human rate for GPT-6 Astra |
| Commas and periods where people use dashes | n/a | Put asides in commas or parentheses | Measured, third party: Graphite (16 Sep 2026), Astra uses em dashes about one-eighth as often as human writers. Wikipedia says commas and periods are now "its own sign" (citation needed on the page). The rule's "or parentheses" matters here: an aside does not have to become a new sentence |

## What OpenAI's guide says about style

The GPT-6.2 Astra guide says the model "is more concise and direct by
default than earlier models" and advises revisiting "be concise"
instructions when migrating. Its suggested prompts ask for "terminology
the user and sources use", key points "up front", and the active voice.
Those match the rules in `SKILL.md` on plain words and on leading with
what the reader came for.

The 6.2 guide does not say that the model overuses lists, tables or
Markdown, but the guide to GPT-6 Astra, which this file missed in
November, does (see the table). So the vendor's account runs: GPT-6
Astra "tends toward detailed, formatted responses"; 6.2 is "more
concise and direct"; for 6.3 there is no statement, and the advice is
to remove broad formatting instructions one at a time. Several people
quoted in one December roundup call 6.3 more flattering than 6.2; that
is about what it agrees with, not how it writes, and is not in the
table.

## Removed in December 2026

Two rows cited Wikipedia's "Mid-2026 and on (GPT-6)" line: a word list
("dependable", "steady", "foster", "leverage", "multifaceted",
"quietly", "universally") and "shorter sentences around a strict 8–20
word limit". Wikipedia's editors commented the line out on 23 December
2026 because its source did not contain the words and they "do not
match anything I'm seeing anecdotally or that is turning up in data
crunching". "Dependable" stays, on Graphite's count. The note that
checklist item 3 should be applied sparingly to GPT output went with
the sentence-length row; nothing now supports it.

## Sources

- Graphite, "AI Tells", 16 September 2026.
  <https://graphite.io/research/ai-tells>
- Graphite, "AI Tells: Opus 5.5 Update", 1 October 2026.
  <https://graphite.io/research/ai-tells-opus-5-5-update>
- OpenAI, "GPT-6 Astra" (model guide), read 25 December 2026.
  <https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra>
- OpenAI, latest-model guide (GPT-6.3 Astra), read 25 December 2026.
  <https://developers.openai.com/api/docs/guides/latest-model>
- Graphite, "AI Tells: Gemini 4 Argon", 21 October 2026, with data files
  for eleven models. <https://graphite.io/research/ai-tells-gemini-4-argon-update>
- OpenAI, "GPT-6.2 Astra" (latest-model guide), read 25 November 2026.
  <https://developers.openai.com/api/docs/guides/latest-model/gpt-6.2-astra>
- Wikipedia, "Signs of AI writing", read 25 November 2026 and, as
  revision 1392986660, 25 December 2026.
  <https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing>
