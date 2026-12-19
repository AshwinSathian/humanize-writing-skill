Hi Marcus,

Before you dig into the desktop app, here's why the local cache lives in SQLite and not plain JSON files.

Up to version 3.2 we kept each note as its own JSON file, and the app read every one of those files at launch. For most people that was fine. For anyone with more than 10,000 notes, though, startup took 8 to 12 seconds. With SQLite the app reads only what it needs, when it needs it, and those same users now see startup in under a second.

Reliability was the other big reason. Writing JSON wasn't atomic, so if the app crashed partway through a save, the note could be left half-written and corrupted. Going by support tickets, that happened about twice a month. SQLite transactions make each write atomic: a save either finishes completely or doesn't happen at all, so a crash no longer leaves notes broken.

There is one cost. You can't open the cache in a text editor anymore. When you need to inspect it while debugging, use the `sqlite3` command-line tool. Any change that moves away from SQLite would need to keep both the fast startup and the crash safety, so it's worth checking a proposal against those two first.

Happy to walk through the schema with you once you're settled in.
