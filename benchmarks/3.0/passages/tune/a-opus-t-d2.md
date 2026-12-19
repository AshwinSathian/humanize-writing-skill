Marcus,

We keep the local cache in SQLite because the JSON-file approach broke down for users with large libraries, both in startup time and in data safety. We used JSON files until version 3.2 and switched after that.

The first problem was startup. With JSON, the app read every file at launch, so users with over 10,000 notes waited 8 to 12 seconds before they could do anything. With SQLite, the same users start up in under a second.

The second problem was corruption. A JSON save isn't atomic, so if the app crashed partway through writing a file, that note was left corrupted. Judging by support tickets, this happened about twice a month. SQLite's writes are atomic, so a crash mid-save leaves the previous version intact.

The cost is that you can't open the cache in a text editor to see what's in it. Use the sqlite3 command-line tool instead. If you're thinking of proposing a different storage format, it would need to keep startup fast at 10,000+ notes and keep writes atomic, since those are the two problems the switch solved.
