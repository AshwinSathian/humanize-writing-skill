**BIL-2291: Fix invoice CSV export timeout on large accounts**

## Problem

The invoice CSV export times out in production for accounts with more than 10,000 invoice lines. The cause is in `export_rows()`: it runs a separate query for every line to fetch that line's tax rate.

## What changed

- The main export query now joins `tax_rates`, so the rate comes back with each line and the per-line query is gone.
- Rows are written to the CSV in batches of 500.

There is no database migration.

## Where to look hardest

- **The join in the main query.** It replaces the per-line lookup, so every line needs to come back exactly once and with the same rate the old lookup returned.
- **Credit notes.** They go through `export_rows()` too, and I have not tested them (see below).

## Testing

- The golden test passes, and the output is identical to the old output for the 3 sample accounts.
- I timed the largest file (48,200 lines) on staging with the timeout switched off: 94 s before, 6.1 s after. That is one run each, so treat the numbers as indicative.

## Not tested

- **Credit notes.** None of the 3 sample accounts had any, so the golden test doesn't cover that path.
- **Production.** The timing above is from staging only.

## Alternatives I dropped

- **Caching tax rates in memory.** This gives stale rates if a rate changes while an export is running.
- **Raising the timeout to 120 s.** This only hides the problem.

## Follow-up

This PR leaves the old rate lookup helper in place. Deleting it would be a separate PR, and Lena hasn't agreed to that yet.
