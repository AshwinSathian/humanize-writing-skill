Your reviewer is wrong on this one: that's Linus Torvalds' message for the first commit in the Linux kernel's git repo (1da177e4c3f4, April 2005), written long before AI writing tools existed. If you're importing that history, I'd leave it verbatim, since it's a historical record and people recognize it.

If you're using it as the basis for your own commit, the problem is that it describes someone else's project, so rewording won't help much. But here's a plainer version if you want one:

```
Linux-2.6.12-rc2

Initial import into git, without the full history. We have the history,
but it's about 3.2GB once imported, and we don't have good tooling for
that yet. We can always put it in a separate historical archive later.
```

If this is for a different repo, tell me what you're importing and why the history is being left out, and I'll write a message that fits.
