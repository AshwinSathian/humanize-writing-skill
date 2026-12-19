**Scheduled change: transcoding pipeline v2.0, Sunday 10 January, 03:00–04:00 UTC**

On Sunday 10 January we're moving all video processing to our new transcoding pipeline (v2.0).

**What to expect**

- Uploads made between 03:00 and 04:00 UTC will be queued instead of processed immediately. Nothing is dropped; queued uploads will process in the order they were received once the window ends.
- API clients may get brief 503 responses during the window. Please retry these.
- Videos that are already published won't be re-encoded.

**Why we're doing this**

In testing, v2.0 cut processing time by 20–35% for most videos. Clips under 2 minutes will see smaller improvements.

**Rollback**

If post-cutover checks fail, we'll switch back to the current pipeline within 15 minutes.

Full details are in change request CR-2048.
