**Retry failed webhook deliveries with exponential backoff (WH-412)**

Webhook deliveries to customer endpoints now retry on failure instead of giving up after one attempt. This fixes WH-412, where a customer lost events during their own outage last month because each delivery got a single try.

Priya, please look closely at the backoff cap logic in `delivery.py`. I wrote most of this on the train home, so that's where I'd most expect a mistake.

**What changed**

- A failed delivery is retried up to 5 times, with exponential backoff that starts at 2 seconds and is capped at 5 minutes.
- Only 5xx responses and timeouts trigger a retry. A 4xx response is treated as final and not retried.
- New setting `WEBHOOK_MAX_RETRIES` controls the retry count. It defaults to 5.

**Tests**

Tests for the retry behavior are in `tests/test_webhook_retry.py`.

**What to check**

- The backoff cap in `delivery.py`: the delay should never exceed 5 minutes.
- That 4xx responses stop after the first attempt and 5xx responses and timeouts retry.
- That `WEBHOOK_MAX_RETRIES` is read correctly and the default of 5 applies when it isn't set.
