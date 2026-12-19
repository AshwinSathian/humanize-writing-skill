Marcus,

We moved the local cache from JSON files to SQLite for two reasons: startup speed for users with large libraries, and notes getting corrupted when the app crashed mid-save. We used JSON files until version 3.2.

With JSON, the app read every file at launch. For users with over 10,000 notes, that meant startup took 8 to 12 seconds. With SQLite, the same users start up in under a second.

SQLite also gives us atomic writes: a save either completes or doesn't happen. With JSON, a crash in the middle of writing a file could leave the note corrupted, and support tickets showed that happening about twice a month.

The cost is that you can no longer open the cache in a text editor to see what's in it. Use the `sqlite3` command-line tool instead. If you're thinking of proposing a change to the storage layer, startup time at 10,000+ notes and crash safety during saves are the two things it would need to hold up on.
