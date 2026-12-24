**BIL-2291: Fix invoice CSV export timeout for large accounts**

Invoice CSV export times out in production for accounts with more than 10,000 lines. The cause is the slow path in `export_rows()`, which runs one query per invoice line to get the tax rate.

**What changed**
- The main query now joins `tax_rates`, replacing the per-line rate lookups.
- Rows are now written in batches of 500.
- There is no database migration.

**Where to look hardest**
- **Credit notes:** they go through the same function, and this change hasn't been checked against them (none of the sample accounts had any).
- **The `tax_rates` join:** please check that it picks the same rate the old lookup did, and that it can't drop or duplicate lines (for example, a line with no matching rate, or more than one).

**Testing**
- The golden test passes, with identical output for the 3 sample accounts.
- On staging, with the timeout off, a 48,200-line file took 94 s before and 6.1 s after. This was one run each.

**Not tested**
- Credit notes.

**Alternatives rejected**
- **Caching rates in memory:** gives stale rates if a rate changes mid-export.
- **Raising the timeout to 120 s:** only hides the problem.

**Not in this PR**
- Deleting the old rate lookup helper. This may become a follow-up PR, but Lena hasn't agreed to it yet.
