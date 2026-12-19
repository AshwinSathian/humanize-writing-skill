**Scheduled migration to transcoding pipeline v2.0: Sunday 10 January**

On Sunday 10 January, we are moving all video processing to the new transcoding pipeline (v2.0).

**What to expect**
- Uploads made between 03:00 and 04:00 UTC will be queued instead of processed. No uploads will be dropped. Once the window ends, queued uploads will be processed in the order they were received.
- API clients may see brief 503 errors during the window. Please retry these requests.
- Videos that are already published will not be re-encoded.

**Performance**
In our tests, processing time dropped by 20–35% for most videos. Clips shorter than 2 minutes will see smaller gains.

**Rollback**
If post-migration checks fail, we will switch back to the old pipeline within 15 minutes.

Full details are in change request CR-2048.
