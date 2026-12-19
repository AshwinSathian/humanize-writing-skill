Elena,

You can promise customers that price and stock are real-time, but not that new or edited product names and descriptions are searchable right away. Those can be up to 24 hours stale. Price and stock aren't stored in the search index at all. They are looked up live, so they are always current.

The index is rebuilt in full once a night at 02:00 UTC. With 1.2 million products, the rebuild takes about 40 minutes. A product edited at 02:05 won't show up in search results until the next night's rebuild, which is where the 24-hour worst case comes from.

We did try updating the index on every edit in 2024. It worked for single edits, but during bulk imports it slowed the admin panel by roughly 5x, so we went back to the nightly rebuild. A per-edit update is still possible on our current Elasticsearch 8.11 setup, and we estimate about 3 weeks of work. That estimate doesn't include a fix for the bulk-import slowdown, so I'd want to check how we'd handle that before committing to a date.

If the customer needs edited names and descriptions to be searchable within minutes, that is a 3-week project, and I'd hold off on promising it until it's scheduled. If next-day searchability of text changes is enough, we can commit to that today.
