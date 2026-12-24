**BIL-2291: Batch tax-rate lookup in invoice CSV export**

## Summary

Invoice CSV export times out in production for accounts with more than 10,000 lines. The cause is the slow path in `export_rows()`, which runs one query per line to get the tax rate. This PR joins `tax_rates` into the main query and writes rows in batches of 500.

On a 48,200-line file in staging, export time dropped from 94 s to 6.1 s. That was one run before and one run after, with the timeout turned off.

No database migration.

## Review focus

- **The join.** Check that it returns the same rate the per-line lookup returned for every line.
- **Batch boundaries.** Check that no rows are dropped or duplicated where one batch ends and the next begins.

## Not tested

- **Credit notes.** They go through the same function, but none of the three sample accounts had any, so the golden test doesn't cover them.
- **Timing with the real production timeout.** The only timing run was on staging, once each way.

## Not in this PR

- **Old rate lookup helper.** It is still in the code. Deleting it is planned as a follow-up PR, but Lena hasn't agreed to that yet.

## Tested

- Golden test passes. Output is identical for the 3 sample accounts.

## Approaches I dropped

- **Caching rates in memory.** It would give stale rates if a rate changed during an export.
- **Raising the timeout to 120 s.** It hides the slowness without fixing it.
