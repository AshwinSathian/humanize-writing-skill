**Fix invoice CSV export timeout for accounts with more than 10,000 lines (BIL-2291)**

Invoice CSV export times out in production for accounts with more than 10,000 lines. This PR fixes the cause in `export_rows()`, which ran one query per line to get the tax rate.

## What changed

- The main query now joins `tax_rates`, so each line gets its rate in the same query.
- Rows are written in batches of 500.
- No database migration.

## Alternatives I rejected

- **Cache tax rates in memory.** Rejected because it gives stale rates if a rate changes during an export.
- **Raise the timeout to 120 s.** Rejected because it hides the slowness without fixing it.

## Results

On staging, with the timeout disabled, a 48,200-line export took 94 s before this change and 6.1 s after. Each was a single run.

The golden test passes, and output is identical for the 3 sample accounts.

## Where to look hardest

- The new join in the main query of `export_rows()`. Check that it returns the same tax rate per line that the old lookup did.
- The batched writes. Check the batch boundaries and the final partial batch.

## Not tested

- **Credit notes.** They go through the same function, but none of the 3 sample accounts had any, so the golden test does not cover them.
- **Repeated timing runs.** Each timing was a single run on staging. Production timing is unmeasured.

## Follow-up

This PR does not delete the old rate lookup helper. Deleting it is a possible follow-up PR. Lena has not agreed to that yet.
