Elena,

Our product search index is rebuilt once a night, starting at 02:00 UTC and finishing about 40 minutes later. We chose this over updating the index on every edit because we tried per-edit updates in 2024 and they caused problems. When the team ran bulk imports, the admin panel slowed down by roughly five times. With 1.2 million products in the catalogue, a single large import can trigger a huge number of updates at once, and the people doing the editing pay for it. The nightly rebuild does all of that work while almost no one is using the system.

For the customer conversation, price and stock aren't stored in the search index at all. They're looked up live every time someone searches, so they're always current. What can lag is product names and descriptions. If someone edits a product's name or description, search will still match on the old text until the next nightly rebuild, so it can be up to about 24 hours out of date.

If the customer needs edits to names and descriptions to show up in search immediately, we can build that, but the estimate is about three weeks of engineering work. We'd also need to design it so bulk imports don't slow the admin panel again. If what they care about is accurate pricing and availability, we already provide that in real time and can promise it today. I'd suggest finding out which of the two they mean before committing to anything.
