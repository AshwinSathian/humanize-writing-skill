Marcus, here's the background on why our desktop app's local cache lives in SQLite instead of plain JSON files.

Up through version 3.2 we stored notes as JSON files, and it worked fine until users accumulated a lot of notes. At launch, the app read every file, so startup time grew with note count. For users with more than 10,000 notes, that meant waiting 8 to 12 seconds before the app was usable. With SQLite, we no longer have to load everything up front, and startup for those same users is now under 1 second.

The second reason is reliability. SQLite gives us atomic writes: a save either completes fully or doesn't happen. With JSON files, a crash in the middle of a save could leave a note half-written and corrupted. Judging by support tickets, this was happening about twice a month, and each case meant a user losing data. That alone would have justified the move.

The tradeoff is debuggability. You can't open the cache in a text editor the way you could with JSON, so use the `sqlite3` command-line tool to inspect it instead. It's a small adjustment, and we judged it well worth it for the speed and safety gains. If you're considering changes to the storage layer, it's worth keeping those two wins, fast startup at scale and crash-safe writes, as the baseline any proposal needs to preserve.
