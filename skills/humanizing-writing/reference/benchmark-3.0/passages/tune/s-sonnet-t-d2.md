Marcus, the short version: we moved the local cache from JSON files to SQLite in version 3.2 because the JSON approach was slow to start and could lose data on a crash.

The first problem was startup time. With JSON, every note was its own file and the app read all of them at launch. For users with more than 10,000 notes, that meant 8 to 12 seconds before the app was usable. With SQLite, the same users start in under 1 second.

The second problem was corruption. A crash in the middle of a save could leave a note half-written. Judging by support tickets, this happened about twice a month. SQLite writes are atomic, so a save either completes or doesn't happen, and a crash can't leave a damaged note behind.

The cost is that you can't open the cache in a text editor anymore. To inspect it, use the sqlite3 command-line tool. If you propose changes to the cache, keep in mind that any alternative needs to match these two results: fast startup with a large note count, and safe writes on a crash.
