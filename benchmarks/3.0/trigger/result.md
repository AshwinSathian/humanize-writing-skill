# Trigger test: result

Run 19 December 2026 with the 2.2.1 description, as `preregistration.md`
describes.

| | Sonnet | Opus |
|---|---|---|
| Invoked where it applies, of 10 | 8 | 10 |
| Invoked where it does not, of 10 | 0 | 0 |

Sonnet did not invoke it for "Write a status update for my manager..."
or for "This reads like ChatGPT wrote it, make it sound like a person".
An earlier single probe the same day, with the landlord email, also got
no call from Sonnet; in this run it did, so the call varies from run to
run.

**Decision.** The rule asked the candidate for at least 3 more "should"
calls than 2.2.1's 18 of 20, which no description can reach, so the
candidate (`desc-b.txt`) was not run and the description is unchanged.
The rule was set too high for a baseline this close to the ceiling. A
future test should use repeated runs per prompt so that one or two
misses can be told apart from noise.
