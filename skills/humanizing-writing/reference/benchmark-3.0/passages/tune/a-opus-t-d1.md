**Retry failed webhook deliveries with exponential backoff (WH-412)**

Webhook deliveries to customer endpoints now retry on failure. Until now we made one attempt and dropped the event if it failed. Priya, please look closely at the backoff cap logic in `delivery.py`.

**Why:** In WH-412, a customer lost events during their own outage last month. Every delivery attempt during their downtime failed once and was never retried.

**What changed:**
- A failed delivery is retried up to 5 times, with exponential backoff that starts at 2 seconds and is capped at 5 minutes.
- Only 5xx responses and timeouts trigger a retry. A 4xx means the request itself was rejected, so retrying won't help, and we don't.
- A new setting, `WEBHOOK_MAX_RETRIES`, controls the retry count. It defaults to 5.

**Tests:** Added in `tests/test_webhook_retry.py`.

**What to check:**
- The backoff cap in `delivery.py`: whether the delay stops growing at 5 minutes and doesn't go past it on later retries.
- Whether the split between retryable and non-retryable responses (5xx and timeouts vs. 4xx) matches what you'd expect.
