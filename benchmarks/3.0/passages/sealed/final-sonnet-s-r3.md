On Sunday 10 January, Framewise will move all video processing to its new transcoding pipeline (v2.0).

Uploads made between 03:00 and 04:00 UTC will queue instead of processing. None will be lost or skipped, and they will start processing in the order they arrived. API clients may see brief 503 errors during this window and should retry.

In our tests, processing time dropped by 20-35% for most videos. We expect smaller gains for clips shorter than 2 minutes. Videos that are already published will not be re-encoded.

If post-migration checks fail, we will roll back to the old pipeline within 15 minutes. Full details are in change request CR-2048.
