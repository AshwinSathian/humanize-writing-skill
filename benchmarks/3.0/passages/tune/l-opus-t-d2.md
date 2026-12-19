Hi Marcus,

The desktop app keeps its local cache in SQLite for two reasons: startup speed and data safety. We used plain JSON files up to version 3.2 and switched because of problems with both.

The first was startup time. With JSON, the app read every cache file at launch, so startup grew with the size of the library. Users with more than 10,000 notes waited 8 to 12 seconds before the app was usable. With SQLite, the app queries only what it needs, and those same users now start up in under a second.

The second was corruption. A JSON save that was interrupted by a crash could leave a file half-written. Based on support tickets, that corrupted notes about twice a month. SQLite writes are atomic: a transaction either commits completely or not at all, so a crash mid-save leaves the previous version intact.

The cost is that you can no longer open the cache in a text editor to see what's in it. Use the `sqlite3` command-line tool to inspect it instead.

If you're thinking about changing how the cache is stored, check the change against these two cases: startup time for a library of 10,000+ notes, and what happens to the data if the app crashes mid-write.
