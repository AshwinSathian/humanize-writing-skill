**BIL-2291: Fix invoice CSV export timeout on large accounts**

The invoice CSV export times out in production for accounts with more than 10,000 lines. The slow path in `export_rows()` ran one query per line to fetch the tax rate. This PR joins `tax_rates` in the main query, so the rate arrives with each line, and writes the rows in batches of 500. There is no database migration.

## What to look at hardest

- **Credit notes are untested.** They go through `export_rows()` too, but none of the sample accounts I tested had any. Please read that path with the new join in mind.
- **The join itself.** Every exported line now gets its tax rate from the join instead of the per-line lookup, so a mistake there would put wrong rates in the file.
- **The batched writes**, which are new in this PR.

## Testing

- The golden test passes, with identical output for the 3 sample accounts.
- On a 48,200-line file in staging, the export took 94 s before the change and 6.1 s after. The timeout was switched off for both runs and I ran each only once, so treat the numbers as rough.

## Alternatives I dropped

- **Caching the rates in memory.** If a rate changes during an export, the rest of the file gets the stale rate.
- **Raising the timeout to 120 s.** This only hides the problem.

## Not in this PR

The old rate lookup helper is still in place. Deleting it is the next step, possibly as a follow-up PR, but Lena hasn't agreed to that yet.
