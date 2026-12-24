## BIL-2291: Speed up invoice CSV export for large accounts

Invoice CSV export times out in production for accounts with more than about 10,000 lines. The slow path in `export_rows()` runs one query per line to look up the tax rate.

### What changed

- The main export query now joins `tax_rates`, so each row gets its rate in a single query.
- Rows are written in batches of 500.
- No database migration.

### Results

Staging, 48,200-line export, timeout disabled, one run each:

- Before: 94 s
- After: 6.1 s

### Alternatives I dropped

- **Cache rates in memory:** rejected because an export running while a rate changes would use stale rates.
- **Raise the timeout to 120 s:** rejected because it hides the problem rather than fixing it.

### Please look hardest at

- **The tax rate join.** Confirm it picks the same rate per line that the old per-line lookup did, especially for lines dated around a rate change.
- **Batching.** Check that no rows are dropped or duplicated at batch boundaries, including the final partial batch.

### Not tested

- **Credit notes.** They go through the same function, but none of the three sample accounts had any, so the golden test does not cover them. This is the main gap.
- **Performance beyond one file.** The timings come from a single run each on one 48,200-line file.
- **Other account shapes.** Only the three golden-test sample accounts were compared for identical output.

### Not in this PR

The old rate lookup helper is still in the codebase. Deleting it is a possible follow-up, pending agreement from Lena.
