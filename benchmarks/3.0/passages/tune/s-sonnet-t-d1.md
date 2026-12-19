**Retry failed webhook deliveries (WH-412)**

Webhook deliveries to customer endpoints now retry on failure instead of giving up after one attempt. Please look closely at the backoff cap logic in `delivery.py`.

**Why**

WH-412: a customer lost events during their own outage last month. With a single attempt, any failure on their side meant the event was dropped.

**What changed**

- A failed delivery is retried up to 5 times, with exponential backoff starting at 2 seconds and capped at 5 minutes.
- Only 5xx responses and timeouts trigger a retry; 4xx responses do not.
- The retry count is set by the new `WEBHOOK_MAX_RETRIES` setting, which defaults to 5.
- Tests are in `tests/test_webhook_retry.py`.

**What to check**

- The backoff cap logic in `delivery.py`, which is the part I most want a second pair of eyes on.
- That the retry conditions match what you'd expect: 5xx and timeouts retry, 4xx does not.

I wrote most of this on the train home, so please read it with that in mind.
