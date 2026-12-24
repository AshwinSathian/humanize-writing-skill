**BIL-2291: Fix invoice CSV export timeout for large accounts**

Invoice CSV exports time out in production for accounts with more than 10,000 lines, because `export_rows()` runs one query per invoice line to get its tax rate. This PR joins `tax_rates` in the main query instead and writes the rows in batches of 500. There is no database migration.

**Where to look hardest**

- **The `tax_rates` join in `export_rows()`:** please check that it returns exactly one row per invoice line, with the same rate the per-line lookup would have given. A missing or duplicate match could drop or repeat lines in the CSV.
- **Credit notes:** they go through the same function, and I haven't tested them. Please check whether the new query handles them correctly.

**Testing**

The golden test passes, and the output is identical for the 3 sample accounts. None of those accounts had any credit notes.

On staging, with the timeout off, an export of 48,200 lines took 94 s before the change and 6.1 s after. That is a single run of each version, so treat the numbers as approximate. I haven't tested the export in production.

**Alternatives I dropped**

- Caching tax rates in memory gives stale rates if a rate changes mid-export.
- Raising the timeout to 120 s would only hide the problem.

The old rate lookup helper is still in the code. I may delete it in a follow-up PR, but Lena hasn't agreed to that yet.
