On Sunday 10 January, we will move all video processing to the v2.0 transcoding pipeline. Uploads made between 03:00 and 04:00 UTC will queue instead of processing. Queued uploads will be processed in arrival order, and none will be dropped.

In our tests, processing time fell 20–35% for most videos. We expect smaller gains for clips shorter than 2 minutes.

If checks fail, we will switch back to the previous pipeline within 15 minutes.

Videos already published will not be re-encoded.

API clients may receive brief 503 errors during the window. Retry those requests.

Full details are in CR-2048.
