## Add retry with exponential backoff for webhook deliveries

### What changed
Webhook deliveries to customer endpoints now retry on failure instead of giving up after a single attempt.

- Up to 5 retries, with exponential backoff starting at 2 seconds and capped at 5 minutes.
- Only 5xx responses and timeouts trigger a retry. 4xx responses do not, since those indicate a problem with the request or endpoint config that retrying won't fix.
- New setting `WEBHOOK_MAX_RETRIES` (default `5`) controls the retry limit.

### Why
Fixes WH-412. A customer lost events during their own outage last month because we made one attempt and dropped the delivery. Retrying with backoff gives their endpoint time to recover without us hammering it.

### What to check
- **Backoff cap logic in `delivery.py`**: please look at this closely. I want a second pair of eyes on whether the delay grows as intended (2s, 4s, 8s, ...) and is correctly capped at 5 minutes.
- Retry conditions: confirm that only 5xx and timeouts retry, and that 4xx fails immediately.
- `WEBHOOK_MAX_RETRIES` is respected, including when set to a non-default value.

### Tests
New tests are in `tests/test_webhook_retry.py`.

### Note
I wrote most of this on the train, so extra scrutiny is welcome, especially on edge cases I may have missed.
