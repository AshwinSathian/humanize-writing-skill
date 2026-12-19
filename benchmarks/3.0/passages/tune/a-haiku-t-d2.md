We moved the local cache from JSON files to SQLite in version 3.2, mainly to fix startup time. Before 3.2, the app read every note file at launch. Users with more than 10,000 notes waited 8 to 12 seconds to start. With SQLite, those same users start in under a second.

SQLite also fixed a reliability problem. A crash during a JSON save could corrupt notes, which support tickets suggested happened about twice a month. SQLite writes are atomic, so a save either completes fully or doesn't apply at all.

The tradeoff is that you can't open the cache in a text editor. To inspect it, use the sqlite3 command-line tool. Keep that in mind when you debug, because you can't just open a file and read what's stored.
