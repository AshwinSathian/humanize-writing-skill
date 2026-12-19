Prices and stock are always current, because search looks them up live. Product names and descriptions can be up to 24 hours behind, because they come from the index, which is rebuilt in full every night at 02:00 UTC. The rebuild takes about 40 minutes across our 1.2 million products.

We chose nightly rebuilds because we tried updating the index on every edit in 2024, and during bulk imports it slowed the admin panel by roughly 5x. A nightly rebuild avoids that cost.

If the customer needs name and description changes to appear in search within minutes, we would need a per-edit update path to our Elasticsearch 8.11 index. We estimate that at about 3 weeks of work, and it would also need to handle bulk imports without repeating the 2024 slowdown. The decision for the customer is whether a delay of up to 24 hours on names and descriptions is acceptable.
