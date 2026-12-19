## Retry failed webhook deliveries

Webhook deliveries to customer endpoints now retry on failure. Before this change, a delivery that failed got one attempt and then gave up. This fixes WH-412, where a customer lost events during their own outage last month.

### What changed

- A delivery that fails with a 5xx response or a timeout is retried up to 5 times after the first attempt.
- Retries use exponential backoff starting at 2 seconds, capped at 5 minutes.
- 4xx responses are not retried. A client error will likely fail the same way again.
- The retry limit is set by `WEBHOOK_MAX_RETRIES`, which defaults to 5.

### What to check

- The backoff cap logic in `delivery.py`. This is the part I most want a close read on.
- That 4xx responses are not retried, and that 5xx responses and timeouts are.
- That `WEBHOOK_MAX_RETRIES` is read and applied in `delivery.py`.
- That the new tests in `tests/test_webhook_retry.py` cover the cases above.
