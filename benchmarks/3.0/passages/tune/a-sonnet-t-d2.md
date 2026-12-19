Marcus, the short version: we moved the local cache from JSON files to SQLite in version 3.2's successor because JSON had two problems we couldn't fix cheaply, slow startup for large libraries and corrupted notes after crashes.

Until 3.2 each note was a JSON file, and the app read every file at launch. For users with more than 10,000 notes, startup took 8 to 12 seconds. With SQLite the same users start in under 1 second.

The second problem was data loss. A crash in the middle of saving a JSON file could leave that note corrupted, and judging by support tickets this happened about twice a month. SQLite gives us atomic writes, so a save either completes or doesn't happen.

The cost is that you can't open the cache in a text editor anymore. When you need to inspect it, use the sqlite3 command-line tool. If you propose changes, such as going back to files or changing the schema, these are the numbers to beat: sub-second startup at 10,000+ notes and no corruption on crash.
