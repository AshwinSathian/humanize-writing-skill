**Planned change: video processing moves to transcoding pipeline v2.0**

On Sunday 10 January, we will move all video processing to the new transcoding pipeline (v2.0). Uploads made between 03:00 and 04:00 UTC will queue instead of processing. No uploads are dropped, and queued uploads process in the order they arrived.

In testing, processing time fell 20–35% for most videos. Clips shorter than 2 minutes should see smaller gains.

What to expect:
- Videos already published will not be re-encoded.
- API clients may get brief 503 errors during the change. Retry those requests.

If checks fail, we switch back to the previous pipeline within 15 minutes.

Full details are in change request CR-2048.
