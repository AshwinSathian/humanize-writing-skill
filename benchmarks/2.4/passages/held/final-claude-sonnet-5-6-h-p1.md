**BIL-2291: Fix invoice CSV export timeout for large accounts**

Invoice CSV export times out in production for accounts with more than 10,000 lines. The cause is the slow path in `export_rows()`, which runs one query per line to get the tax rate. This PR joins `tax_rates` in the main query instead and writes rows in batches of 500. There is no database migration.

**Please look hardest at credit notes.** They go through the same function, but none of the sample accounts had any, so I haven't checked how they come out after this change.

**Testing**

- The golden test passes, with identical output for the 3 sample accounts.
- On staging, a 48,200-line file took 94 s before and 6.1 s after. This was with the timeout off and only one run of each.

**Not tested**

- Credit notes.

**Alternatives I dropped**

- Caching rates in memory would give stale rates if a rate changed mid-export.
- Raising the timeout to 120 s would only hide the problem.

**Possible follow-up**

Deleting the old rate lookup helper is not part of this PR. It may become a follow-up, but Lena hasn't agreed to that yet.
