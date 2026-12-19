Elena, short version: search is already real-time for price and stock, but not for product names and descriptions. Making those real-time is possible, at an estimated 3 weeks of engineering work, so it shouldn't be promised to the customer until that work is scheduled.

Today the search index is rebuilt once a night, starting at 02:00 UTC and finishing in about 40 minutes, across all 1.2 million products. Price and stock aren't stored in the index; they're looked up live whenever results are shown, so customers always see current values. Names and descriptions come from the index, so an edit can take up to 24 hours to show up in search.

We tried updating the index on every edit in 2024. During bulk imports, when thousands of products change at once, it slowed the admin panel by roughly 5x, so we went back to the nightly rebuild. Real-time updates would need to be built so that bulk imports don't cause that slowdown, and that is where the 3-week estimate comes from.

What to tell the customer depends on what they mean by "real-time." If they care about prices and availability, we can promise that now. If they need renamed or newly described products to be searchable within minutes, that's the 3-week project, and the commitment should wait until it's planned.
