**BIL-2291: Fix invoice CSV export timeout on large accounts**

Invoice CSV export times out in production for accounts with more than 10,000 lines, because `export_rows()` ran one query per line to get the tax rate. This PR joins `tax_rates` in the main query instead and writes rows in batches of 500. There is no database migration.

On staging, with the timeout off, exporting a 48,200-line file took 94 s before the change and 6.1 s after. That is one run each, so treat the numbers as approximate.

**Where to look hardest**

- **The `tax_rates` join in `export_rows()`.** Please check that it returns exactly one row per invoice line with the same rate the per-line lookup gave. A line with no matching rate, or with more than one, is where a join could drop or duplicate rows.
- **Credit notes.** They go through the same function, and I haven't tested them. If you know of a way their tax rates differ from ordinary invoice lines, please flag it.

**Testing**

The golden test passes, and the output is identical for the 3 sample accounts. None of those accounts has credit notes, so the test says nothing about them.

**Alternatives I dropped**

- Caching rates in memory: the export would use stale rates if a rate changed while it was running.
- Raising the timeout to 120 s: this would hide the slow queries without fixing them.

**Possible follow-up**

The old rate lookup helper is still in the code. I may delete it in a separate PR, but Lena hasn't agreed to that yet.
