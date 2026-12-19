# Other tells

Until 3.0.0 this table was part of `SKILL.md`. It moved here because no current Claude model in this repo's tests produced these patterns often enough for the rules to act on (`benchmark-3.0/result.md`), and the table loaded on every use. It is still a fair list of what older models and other model families do.

Patterns that no rule in `SKILL.md` names. A single one proves little. Several
together are the signal.

| Tell | Why it reads as artificial |
|---|---|
| Trailing "-ing" clause ("..., underscoring its importance") | Attaches significance to a fact without evidence. Measured at 2–5x the human rate (Reinhart et al. 2025) |
| Significance inflation ("pivotal", "testament to", "plays a crucial role") | Grand and vague is safer than specific |
| Noun-built phrases ("the implementation of", "utilization") | Reads as bureaucratic. Measured at 1.5–2x the human rate (same study) |
| "Not only X but also Y" | Inflates one point into two |
| Rule-of-three padding | Suggests thoroughness the content lacks |
| "Moreover", "Furthermore", "In conclusion" plus recap | Connectors and endings that fit any text |

Sources: `research/2026-update.md`. Habits reported for
specific model versions, with evidence grades:
`claude-tics.md`, `gpt-tics.md`,
`gemini-tics.md`.

An em dash is a habit of the same kind: fine for a break that a comma would hide, and a tell when every aside gets one. Rates by model are in the habit files.
