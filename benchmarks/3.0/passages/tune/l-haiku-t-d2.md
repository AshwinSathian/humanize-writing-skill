Marcus,

We moved the local cache from JSON files to SQLite in version 3.2 for two reasons: startup time and data safety.

Startup was the first problem. The JSON version read every note file at launch, so users with more than 10,000 notes waited 8 to 12 seconds for the app to open. With SQLite, the same users start in under a second.

The second problem was corruption. A crash during a save could leave a note file half-written. Judging by support tickets, this happened about twice a month. SQLite gives us atomic writes, so a save either completes or leaves the existing data unchanged, which addresses that failure.

The tradeoff is that you can't open the cache in a text editor. Use the sqlite3 command-line tool to inspect it. Keep this in mind when you debug, and when you propose changes that assume you can read or edit the data by hand.
