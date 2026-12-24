**BIL-2291: Fix invoice CSV export timeout on large accounts**

The invoice CSV export times out in production for accounts with more than 10,000 lines. `export_rows()` was running one query per line to fetch the tax rate. This PR joins `tax_rates` in the main query instead and writes rows in batches of 500. There is no database migration.

## What to look at hardest

Tomasz, please look hardest at the credit note path. Credit notes go through `export_rows()` too, but none of my sample accounts had any, so nothing I ran covers how the new join handles them.

## Testing

- The golden test passes, and the output is identical for the 3 sample accounts.
- The export of a 48,200-line file took 94 s before the change and 6.1 s after. This was on staging with the timeout off, and I ran each only once.

## Not tested

- Credit notes, as above.
- Timing in production, or anywhere with the timeout on.

## Alternatives I dropped

- **Caching tax rates in memory:** this gives stale rates if a rate changes mid-export.
- **Raising the timeout to 120 s:** this only hides the slow query.

## Not in this PR

The old rate lookup helper is still there. Deleting it may be a follow-up PR, but Lena hasn't agreed to that yet.
