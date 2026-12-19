# Trigger test: preregistration

Written 19 December 2026, before any run. Question: does the skill get
invoked when it should, in an ordinary Claude Code session with it
installed?

Method: `trigger.py` runs the 20 prompts in `prompts.json` (10 where the
skill applies, 10 where it does not) once each on Sonnet and on Opus,
with the skill loaded as a plugin, no user settings or MCP servers, and
only the Skill tool allowed. Built-in skills are present, as they are in
real use. Invocation is read from the event stream.

First the 2.2.1 description (`desc-a`). Then a candidate description
(`desc-b.txt`), installed in a temporary copy of the skill folder with
only the description line changed.

Rule: adopt the candidate if, summed over both models, it is invoked on
at least 3 more of the 20 "should" runs than 2.2.1 and on no more of the
20 "should not" runs.

Limit: one run per prompt and model; whether a model calls a skill
varies run to run.
