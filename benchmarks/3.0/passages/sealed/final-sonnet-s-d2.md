Elena, I'd hold off promising real-time search to the customer. Today, a change to a product's name or description can take up to 24 hours to show up in search. Price and stock are not affected, because they are looked up live and are always current.

The search index is rebuilt in full every night at 02:00 UTC. The rebuild takes about 40 minutes for our 1.2 million products. Because only names and descriptions are in the index, an edit made just after a rebuild waits for the next one, which is where the 24-hour worst case comes from.

We have tried updating the index on every edit. In 2024 it slowed the admin panel by roughly 5x during bulk imports, which is why we went back to the nightly rebuild. A per-edit update is still possible, and engineering estimates about 3 weeks of work to do it. That estimate comes from the notes I have, so it is worth confirming with the team before it goes into a commitment, along with how they would avoid repeating the 2024 slowdown.

If the customer needs new or edited products to be searchable within minutes, that is a roadmap item and not something we can promise today. If they mainly care that prices and availability are correct, we already meet that.
