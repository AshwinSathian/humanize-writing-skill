**Subject: Video processing pipeline upgrade (v2.0), Sunday 10 January**

On Sunday 10 January we're moving all video processing to the v2.0 transcoding pipeline. Uploads received between 03:00 and 04:00 UTC will queue instead of processing for the duration of the cutover. No uploads will be dropped, and queued items will process in arrival order.

In testing, processing time fell 20–35% for most videos. Clips under 2 minutes will see smaller gains.

If post-cutover checks fail, we'll roll back to v1 within 15 minutes. Videos already published will not be re-encoded.

API clients may receive brief 503 responses during the window. Please retry those requests.

Full details are in CR-2048.
