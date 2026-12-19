Elena, here is the trade-off behind the nightly search rebuild, so you can decide what to promise the customer.

Our product search index is rebuilt in full once a day, at 02:00 UTC. The rebuild covers all 1.2 million products and takes about 40 minutes. The consequence is that edits to product names and descriptions can take up to 24 hours to show up in search results. Someone who renames a product at 03:00 UTC won't see the new name in search until the next night's rebuild.

Price and stock are not affected. They aren't stored in the search index and are looked up live each time, so customers always see current values. The delay applies only to the text that search matches against: names and descriptions.

We did try updating the index on every edit in 2024. It worked, but during bulk imports it slowed the admin panel by roughly 5x, which made large catalogue updates painful for the people doing them. We went back to the nightly rebuild because it avoids that load and is simple and predictable.

Per-edit updates are still possible. Engineering estimates about 3 weeks of work, and that would need to include a way to avoid repeating the 2024 slowdown during bulk imports. Even then, I'd suggest promising "near-real-time" rather than "real-time" unless engineering confirms otherwise after that work.

For the customer conversation, what we can promise today is live price and stock, with name and description changes appearing in search within 24 hours. Anything faster means committing to the 3-week project first.
