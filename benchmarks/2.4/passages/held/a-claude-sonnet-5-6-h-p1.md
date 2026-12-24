**BIL-2291: fix invoice CSV export timeout for large accounts**

Invoice CSV export times out in production for accounts with more than 10,000 lines. The cause is the slow path in `export_rows()`, which ran one query per line to get the tax rate. This branch joins `tax_rates` in the main query and writes rows in batches of 500. There is no database migration.

**Please look hardest at**

- Credit notes. They go through the same function, but none of the sample accounts had any, so I haven't checked how the change affects them.
- The join on `tax_rates`, which replaces the per-line lookup.

**Testing**

- The golden test passes, with identical output for the 3 sample accounts.
- On staging with the timeout off, a 48,200-line file took 94 s before and 6.1 s after. That is one run each.

**Not tested:** credit notes.

**Alternatives rejected**

- Caching rates in memory would give stale rates if a rate changed mid-export.
- Raising the timeout to 120 s would only hide the problem.

**Possible follow-up:** deleting the old rate lookup helper, perhaps in a separate PR. Lena hasn't agreed to this yet.
