**BIL-2291: fix invoice CSV export timeout for large accounts**

In production, invoice CSV export times out for accounts with more than 10,000 lines. The cause was the slow path in `export_rows()`, which ran one query per line to get the tax rate. The main query now joins `tax_rates`, and rows are written in batches of 500. There is no database migration.

**Please look hardest at**

- **Credit notes.** They go through the same function and I haven't checked them, because none of the sample accounts had any.
- **The `tax_rates` join**, since it replaces the per-line rate lookup.

**Testing**

- The golden test passes, with identical output for the 3 sample accounts.
- On staging with the timeout off, a 48,200-line export took 94 s before and 6.1 s after (one run each).

**Not tested:** credit notes.

**Alternatives I dropped**

- Caching rates in memory would give stale rates if a rate changed mid-export.
- Raising the timeout to 120 s would only hide the problem.

**Possible follow-up:** deleting the old rate lookup helper, maybe in a separate PR. Lena hasn't agreed to this yet.
