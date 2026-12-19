**Retry failed webhook deliveries (WH-412)**

Webhook deliveries to customer endpoints now retry on failure instead of giving up after one attempt. Last month a customer lost events during an outage on their own side (WH-412), and this change keeps those events from being dropped when the outage is short.

**What changed**

- A failed delivery is retried up to 5 times. The delay between attempts grows exponentially, starting at 2 seconds and capped at 5 minutes.
- Only 5xx responses and timeouts trigger a retry. 4xx responses do not.
- The new setting `WEBHOOK_MAX_RETRIES` controls the retry count and defaults to 5.
- Tests are in `tests/test_webhook_retry.py`.

**What to check**

Please look closely at the backoff cap logic in `delivery.py`. I wrote most of this on the train home, so that is the part I would most like a second pair of eyes on.
