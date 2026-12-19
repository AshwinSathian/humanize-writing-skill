**Retry failed webhook deliveries with exponential backoff (WH-412)**

Webhook deliveries to customer endpoints now retry on failure. Before this change we gave up after one attempt, so a customer whose endpoint was down lost every event sent during the outage. That is what happened in WH-412 last month.

**What changed**

- A failed delivery is retried up to 5 times, with exponential backoff that starts at 2 seconds and is capped at 5 minutes.
- Only 5xx responses and timeouts trigger a retry. A 4xx means the request itself was rejected, so sending it again wouldn't help, and we don't.
- The retry count is configurable through the new `WEBHOOK_MAX_RETRIES` setting, which defaults to 5.
- Tests are in `tests/test_webhook_retry.py`.

**What to check**

Please look closely at the backoff cap logic in `delivery.py`. I want to be sure the delay stops growing at 5 minutes and never goes past it. I wrote most of this on the train home, so a careful read of that part is especially welcome.
