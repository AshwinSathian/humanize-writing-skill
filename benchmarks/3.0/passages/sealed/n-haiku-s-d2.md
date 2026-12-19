Hi Elena,

The product search index is rebuilt once a night, at 02:00 UTC, and the rebuild takes about 40 minutes. We chose this because the catalogue has around 1.2 million products, and updating the index on every edit is expensive at that size. In 2024 we tried per-edit updates, and during bulk imports they slowed the admin panel by roughly 5x. The nightly rebuild avoids that load on the system people use to manage products.

The trade-off is freshness. Product names and descriptions can be up to 24 hours out of date in search results. Price and stock are not stored in the index at all. The site looks them up live when a page loads, so those are always current. For most shoppers, a name or description that changed yesterday is a minor issue, but it would matter if a customer needs search to reflect a same-day change.

Real-time search for names and descriptions is technically possible. We estimate it at about 3 weeks of engineering work, and it would need careful handling of bulk imports so the admin panel doesn't slow down again. I'd recommend not promising real-time search to the customer as a general commitment. If they need specific changes to appear quickly, we could discuss a narrower option, such as updating only the products they name, and scope that separately.
