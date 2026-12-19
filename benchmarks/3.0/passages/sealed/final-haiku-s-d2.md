Elena,

Search runs on a full rebuild of the index every night at 02:00 UTC. The rebuild takes about 40 minutes for our 1.2 million products. A product name or description you change shows up in search within 24 hours, and an edit made just after the rebuild starts waits for the following night. Price and stock are never in the index. The site looks them up live, so those are always current in search results.

We tried updating the index on every edit in 2024. During bulk imports, the admin panel slowed down by roughly 5x, which is why we went back to nightly. A per-edit update is possible, but we estimate about 3 weeks of engineering work, and that estimate would also need to cover the bulk-import slowdown.

For the customer decision, I'd promise that prices and stock are always live, and that name and description changes appear in search within 24 hours. Promising real-time search for names and descriptions would require the 3 weeks of work, and we would need to fix the import problem first.
