# Current Gemini Habits

Compiled 25 November 2026 from reports about Gemini 3.1 Pro. Rebuilt 25
December 2026 on Graphite's report on Gemini 4 Argon (released 13
October 2026), which the November compile missed. The evidence is one
large measured study of web articles, one small test by one author and
a vendor launch post. A Gemini 4 Neon is mentioned in reviews; nothing
measures it. Nothing here was measured for this repository, and the
skill's effect on Gemini output has not been tested.
Re-check this file after each Google model release.

Each entry is an instance of a rule already in `SKILL.md`, named in the
third column by its opening words. Nothing here is a banned word.

## Evidence tiers used here

Strongest first:

- **Measured, third party**: Graphite, "AI Tells: Gemini 4 Argon" (21
  October 2026): web articles on 9,973 topics, one written by a person
  before ChatGPT and one by each of eleven models from a single fixed
  prompt. Figures are how many times the human rate a word or frame
  appears at, from Graphite's tables or from this repository's division
  of the rates in its data files. Graphite warns that "large ratios can
  reflect very low usage in the comparison articles". One genre, one
  prompt, no system prompt.
- **Vendor documentation**: Google's launch post for Gemini 4 Argon and
  its prompting guidance.
- **Community report**: one developer's test, named in the row.

## Habits

| Habit | Example | Rule in `SKILL.md` | Evidence |
|---|---|---|---|
| Stock transitions | "furthermore", "conversely", "additionally" | "Moreover", "Furthermore" row under Other tells | Measured, third party: Graphite (21 Oct 2026), "furthermore" at 24x the human rate and in 45% of Argon's articles, "conversely" at 14x the human rate. Among the current models in that data only Gemini does this: Opus 5.5 and GPT-6 Astra use "furthermore" less than people do |
| Stock phrases and guide scaffolding | "fast-paced world", "bridges the gap", "half the battle", "this comprehensive guide", "before diving into" | Stop when the content stops ("Don't announce a point before making it"); Replace a figure of speech with the fact it stands for | Measured, third party: Graphite (21 Oct 2026), "bridges the gap" at 70x the human rate, "fast paced world" at 51x the human rate (43x the human rate in Gemini 3.1 Pro), "half the battle" at 37x the human rate. Google's launch post says Argon "skips clichés throughout the responses"; these counts and the test in the last row say otherwise |
| Definition by contrast | "is not a _, it is", "is not just a _, it is", "is not merely", "more than just" | Deny X only when this reader is likely to believe X | Measured, third party: Graphite (21 Oct 2026), "is not a _ it is" at 92x the human rate (74x the human rate in Gemini 3.1 Pro) and "is not just a _ it is" at 79x the human rate (153x the human rate in 3.1 Pro). The form lost the word "just" and stayed |
| Intensifiers and grand adjectives | "remarkably", "massive", "drastically", "unmatched", "foundational" | Make claims specific and checkable; significance inflation under Other tells | Measured, third party: Graphite (21 Oct 2026), "remarkably" at 33x the human rate, "massive" at 16x the human rate, "drastically" at 12x the human rate |
| Addressing a reader who could be anyone | "whether you are a beginner or a", "you might wonder" | Lead with what the reader came for | Measured, third party: Graphite (21 Oct 2026), "whether you are _ a" at 72x the human rate |
| Even sentence length | n/a | Let sentence length follow the content | Measured, third party: Graphite (21 Oct 2026), standard deviation of sentence length 7.4 words for Argon against 16.9 for the human articles; mean 20.3 against 26.5 |
| Few contractions | "it is", "do not", "let us" throughout a casual piece | Match the voice already there | Measured, third party: Graphite (21 Oct 2026): the words most typical of the human articles against Argon's are all contractions ("it's", "you'll", "they're"), and Argon's own typical phrases include "do not just" and "let us look". The two sets of articles may have been cleaned differently, so treat as probable |
| The same opening across separate runs | "Elevate Your Workday" opening product descriptions from two models; "I am writing to" opening every delay email | Make claims specific and checkable | Community report: Reynaldi Chernando, Puter developer blog (19 Oct 2026), 140 runs of Argon and Gemini 3.8 Flash, his own list of 65 clichés. A small test by one author |
| Long, Latinate, noun-heavy vocabulary (Gemini 3.1 Pro and earlier) | "significant", "increasingly", "methodology" outside technical use | Use the plain verb and the common word | Measured, third party, secondhand: *The Economist* (30 Jul 2026) names Gemini and Claude as the strongest cases. Not re-measured for Gemini 4 |

Em dashes: Argon uses them 38% less often than the human articles do,
which is more than Gemini 3.1 Pro, which had "nearly stopped". The
em-dash rule has something to act on again, but a dash count will not
separate Argon's prose from a person's.

On Graphite's scale for mannered prose, Argon scores about 2.9 times
the human articles, Opus 5.5 about 1.6 and GPT-6 Astra about 1.2. The
scorer was a Claude model, so read the order and not the numbers. And
more tells did not mean readers liked it less: two reviewers
quoted in roundups in November and December 2026 said they prefer
Gemini 4 for writing (read secondhand). This file lists what Gemini repeats, not how good its
prose is.

## What Google's guidance says about style

Google's launch post says Argon has "stronger writing capabilities",
"follows style instructions better than any of our previous Gemini
models", "answers questions more directly with less hedging" and "skips
clichés". Its prompting guide has no section on Gemini 4. The Gemini 3
section still says that "by default, Gemini 3 models provide direct and
efficient answers" and tells prompt writers to "avoid unnecessary or
overly persuasive language". Nothing in either describes Gemini's own
prose habits.

## Sources

- Graphite, "AI Tells: Gemini 4 Argon", 21 October 2026, with data
  files. <https://graphite.io/research/ai-tells-gemini-4-argon-update>
- Graphite, "AI Tells", 16 September 2026 (the Gemini 3.1 Pro figures).
  <https://graphite.io/research/ai-tells>
- Google, "Introducing Gemini 4 Argon", 13 October 2026, read through a
  summarising tool.
  <https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/>
- Google AI Studio, prompting strategies page, read 25 December 2026.
  <https://aistudio.google.com/docs/prompting-strategies>
- Reynaldi Chernando, review of Gemini 4 Argon, Puter developer blog,
  19 October 2026, read through a summarising tool.
  <https://developer.puter.com/blog/gemini-4-argon-review/>
- "How to Spot AI Writing," *The Economist*, 30 July 2026, read
  secondhand. <https://www.economist.com/culture/2026/07/30/how-to-spot-ai-writing>
