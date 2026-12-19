On Sunday 10 January, Framewise will move all video processing to a new transcoding pipeline (v2.0).

Uploads made between 03:00 and 04:00 UTC will be queued instead of processed. No uploads will be lost or skipped, and queued uploads will start processing in the order they arrived. API clients may see brief 503 errors and should retry those requests. Videos that are already published will not be re-encoded.

In our tests, v2.0 cut processing time by 20–35% for most videos. We expect smaller gains for clips shorter than 2 minutes.

If our checks fail, we will switch back to the current pipeline within 15 minutes.

Full details are in change request CR-2048.
