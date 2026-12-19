## Retry failed webhook deliveries (WH-412)

### What changed
Webhook deliveries to customer endpoints now retry on failure instead of giving up after a single attempt.

- Up to 5 retries, using exponential backoff starting at 2 seconds and capped at 5 minutes.
- Only 5xx responses and timeouts trigger a retry. 4xx responses do not.
- New setting `WEBHOOK_MAX_RETRIES`, default `5`.

### Why
Fixes WH-412: a customer lost events during their own outage last month. Previously, any delivery that failed on the first attempt was dropped, so events sent while a customer's endpoint was down were never redelivered.

### What to check
- **Backoff cap logic in `delivery.py`** (please look closely here). Confirm the delay is capped at 5 minutes and that the cap holds for every retry, not just the early ones. Check that the exponential calculation can't overflow or produce an invalid value at high retry counts.
- **Retry classification:** confirm only 5xx responses and timeouts are retried, and that 4xx responses are treated as final.
- **Configuration:** check that `WEBHOOK_MAX_RETRIES` is read correctly, that the default of 5 applies when it's unset, and that setting it to 0 disables retries.
- **Tests:** new cases are in `tests/test_webhook_retry.py`. Check that they cover the backoff sequence, the cap, the 5xx/timeout versus 4xx split, and the retry limit.
