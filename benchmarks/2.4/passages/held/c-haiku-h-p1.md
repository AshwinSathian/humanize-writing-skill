**Join tax rates into the invoice CSV export and write rows in batches (BIL-2291)**

The invoice CSV export times out in production for accounts with more than 10,000 lines. The cause is in `export_rows()`, which runs one query per line to get the tax rate. This PR reads the rates in the main query and writes rows in batches of 500.

On a 48,200-line export on staging, with the timeout off, the run took 94 s before and 6.1 s after. Each number is from a single run.

**Alternatives I dropped**
- Caching rates in memory. Rates would go stale if one changed during an export.
- Raising the timeout to 120 s. That hides the slowness without fixing it.

**Where to look hardest**
- The join in `export_rows()`, which now returns row and rate data from one query.
- The batched write. Check that batch boundaries don't drop or duplicate rows at the end of a batch or file.
- Credit notes. They go through the same function, but none of the three sample accounts had any, so the golden test doesn't cover them.

**What I haven't tested**
- Credit notes, as above.
- Production timing. All timings are from staging.

**Testing**
- The golden test passes. Output is identical for the three sample accounts.

**Not in this PR**
- No database migration.
- Removing the old rate lookup helper would be a follow-up PR. Lena hasn't agreed to that yet.
