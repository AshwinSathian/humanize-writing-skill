## Retry failed webhook deliveries with exponential backoff

Fixes **WH-412**

### Why

Webhook deliveries currently give up after one failed attempt. Last month a customer had an outage on their side, and every event we sent during that window was lost. With retries, a temporary failure on the customer's side no longer means lost events.

### What changed

- Failed webhook deliveries now retry instead of being dropped after the first attempt.
- **Retry conditions:** only 5xx responses and timeouts trigger a retry. 4xx responses do not, since they usually mean the request itself is wrong and resending it won't help.
- **Backoff:** exponential, starting at 2 seconds and capped at 5 minutes.
- **Limit:** up to 5 retries by default.
- **New setting:** `WEBHOOK_MAX_RETRIES` (default `5`) controls the retry limit.

### Tests

Added in `tests/test_webhook_retry.py`.

### What to check

- **Backoff cap logic in `delivery.py`.** This is the part I'd most like a close look at. Assuming the delay doubles each time, the default of 5 retries never reaches the 5-minute cap (2s, 4s, 8s, 16s, 32s). The cap only applies when `WEBHOOK_MAX_RETRIES` is set higher. Please check that the cap actually holds in that case, and look for off-by-one errors in how the delay is calculated.
- **Retry classification.** Confirm that 5xx responses and timeouts retry, that 4xx responses don't, and that nothing else is retried by accident (for example, connection errors that aren't timeouts).
- **Retry count.** "5 retries" should mean 6 total attempts. Please confirm the code and tests agree on that.
