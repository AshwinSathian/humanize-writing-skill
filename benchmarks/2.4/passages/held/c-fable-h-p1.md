**BIL-2291: Fix invoice CSV export timeout for large accounts**

Invoice CSV export times out in production for accounts with more than 10,000 lines. The cause is in `export_rows()`, which ran one query per line to fetch the tax rate. This PR joins `tax_rates` in the main query instead and writes the rows in batches of 500. There is no database migration.

## What to look at hardest

Please look hardest at credit notes. They go through `export_rows()` too, but none of the accounts I tested with had any, so nothing has exercised that path with the new join. If you know of a case where a credit note's tax rate is resolved differently from an invoice line's, that is where I would expect this to break.

## Testing

- The golden test passes.
- The output is identical to the old output for the 3 sample accounts.
- On staging with the timeout turned off, a 48,200-line export took 94 s before the change and 6.1 s after. That is one run each, so treat the numbers as rough.

Not tested: credit notes, as described above.

## Alternatives I dropped

- Caching the rates in memory. If a rate changes while an export is running, the export would use the stale rate.
- Raising the timeout to 120 s. The export would still be slow, and the timeout would only hide that.

## Follow-up

The old rate lookup helper is still in the code. I'd like to delete it, possibly in a follow-up PR, but Lena hasn't agreed to that yet.
