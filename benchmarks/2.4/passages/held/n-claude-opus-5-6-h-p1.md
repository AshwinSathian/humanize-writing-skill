# BIL-2291: Fix invoice CSV export timeouts on large accounts

Invoice CSV export times out in production for accounts with more than 10,000 invoice lines. The cause is in `export_rows()`, which ran a separate query for every line to get its tax rate.

## What changed

- `export_rows()` now gets tax rates by joining `tax_rates` in the main query, instead of looking them up line by line.
- Rows are written in batches of 500.

There is no database migration, and the CSV output is meant to stay the same.

## What to look at hardest

- **The `tax_rates` join.** Please check that every invoice line still appears exactly once with the correct rate. A missing or duplicate match in the join could drop or repeat lines, or put the wrong tax rate on an invoice.
- **Credit notes.** They go through the same function, and I haven't tested them (see below). Please check whether the join handles them correctly.

## Testing

- The golden test passes: output is identical before and after for the 3 sample accounts.
- On staging, with the timeout turned off, an export of 48,200 lines went from 94 s to 6.1 s. That is one run each, so treat the numbers as approximate.

**Not tested:** credit notes. None of the sample accounts had any, so the golden test doesn't cover them.

## Alternatives I dropped

- **Caching tax rates in memory:** the export could use stale rates if a rate changed while it was running.
- **Raising the timeout to 120 s:** this would only hide the slow queries.

## Possible follow-up

The old rate lookup helper is still in the code. I may remove it in a separate PR, but Lena hasn't agreed to that yet.
