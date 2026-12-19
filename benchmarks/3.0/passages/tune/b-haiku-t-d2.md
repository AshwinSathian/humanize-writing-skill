Our desktop app stores its local cache in SQLite instead of plain JSON files because JSON caused two problems before version 3.2.

The first was startup time. With JSON, the app read every note file at launch. Users with more than 10,000 notes saw startup take 8 to 12 seconds. After the switch to SQLite, startup for those same users is under one second.

The second was data safety. If a JSON save crashed partway through, notes could be corrupted. Support tickets suggest this happened about twice a month. SQLite provides atomic writes, so a save either completes fully or leaves the previous data intact.

The trade-off is that the cache can't be opened in a text editor. To inspect it, use the sqlite3 command-line tool. Keep that in mind when you propose changes, especially any that assume someone can read or edit the cache by hand.
