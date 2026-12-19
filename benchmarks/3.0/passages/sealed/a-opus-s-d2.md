Elena,

We can't promise fully real-time search today, but part of it already is real-time, so the answer depends on what the customer needs to see quickly.

Price and stock are always current. They aren't stored in the search index; we look them up live each time results are shown. Product names and descriptions are what can lag. Those come from the index, which we rebuild once a night starting at 02:00 UTC. The rebuild covers all 1.2 million products and takes about 40 minutes, so an edit made just after it finishes won't appear in search for up to 24 hours.

We rebuild nightly because updating the index on every edit slowed down the admin panel. We tried per-edit updates in 2024, and during bulk imports the admin panel ran about five times slower than normal.

Updating the index on each edit is possible again, with an estimated three weeks of work. If the customer cares about price and stock, we can promise that now. If they need edited names or descriptions to be searchable right away, that work has to happen first. Before committing to a date, I'd confirm with engineering how the new approach would avoid the bulk-import slowdown we hit last time.
