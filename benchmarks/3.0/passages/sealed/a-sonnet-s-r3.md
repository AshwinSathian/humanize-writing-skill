On Sunday 10 January, Framewise will move all video processing to a new transcoding pipeline (v2.0).

**What you'll see**
- Uploads made between 03:00 and 04:00 UTC will queue instead of processing. None are dropped, and they will start processing in the order they arrived.
- API clients may get brief 503 errors during the move and should retry.
- Videos that are already published will not be re-encoded.

**Why we're doing it**
In our tests, processing time dropped by 20-35% for most videos. Clips shorter than 2 minutes should see smaller gains.

**If something goes wrong**
If our checks fail, we will switch back to the previous pipeline within 15 minutes.

Full details are in change request CR-2048.
