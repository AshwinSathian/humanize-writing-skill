Marcus, the short version: we moved the local cache from JSON files to SQLite in version 3.2 because JSON was slow to start and could lose data on a crash, and SQLite fixed both.

Before 3.2, the app kept each note as a JSON file and read every one of them at launch. For users with more than 10,000 notes, that made startup take 8 to 12 seconds. With SQLite, the same users start in under 1 second.

The second reason is write safety. SQLite writes are atomic, so a save either completes or doesn't happen. With JSON, a crash in the middle of a save left a note corrupted. Going by support tickets, that happened about twice a month.

The cost is that you can't open the cache in a text editor anymore. Use the `sqlite3` command-line tool to inspect it. If you propose changes to the cache, any alternative would need to keep startup fast at 10,000+ notes and keep writes atomic, since those are the two problems the move solved.
