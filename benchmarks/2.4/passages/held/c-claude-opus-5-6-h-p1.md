**BIL-2291: Fix invoice CSV export timeout on large accounts**

Invoice CSV exports time out in production for accounts with more than 10,000 lines because `export_rows()` runs a separate query for each line to get its tax rate. This PR joins `tax_rates` in the main query instead and writes the rows in batches of 500. There is no database migration.

On staging, with the timeout turned off, an export of 48,200 lines took 94 s before the change and 6.1 s after. Those figures come from one run each.

**What to look at hardest**

- The join to `tax_rates` in `export_rows()`. Please check that each invoice line still appears exactly once with the right rate, including when a line has no matching rate or more than one.
- Credit notes. They go through the same function, and I haven't tested them.

**Testing**

The golden test passes, and the CSV output is identical before and after for the three sample accounts. None of those accounts has any credit notes, so the test doesn't cover them. I also haven't tested the export with the production timeout in place.

**Alternative considered**

I tried caching the tax rates in memory and dropped it, because an export would use stale rates if a rate changed while it was running.

The old rate lookup helper is still in the code. I may remove it in a follow-up PR, but that hasn't been agreed with Lena yet.
