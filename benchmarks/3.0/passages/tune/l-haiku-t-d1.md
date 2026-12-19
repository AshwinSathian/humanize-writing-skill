**Retry failed webhook deliveries to customer endpoints**

Webhook deliveries that fail now retry instead of giving up after one attempt. This fixes WH-412, where a customer lost events during their own outage.

**What changed**
- Deliveries retry up to 5 times. The new `WEBHOOK_MAX_RETRIES` setting controls this and defaults to 5.
- Backoff is exponential, starting at 2 seconds and capped at 5 minutes.
- Only 5xx responses and timeouts trigger a retry. 4xx responses do not.

**What to check**
- Please review the backoff cap logic in `delivery.py` closely. Assuming the delay doubles on each retry, the default schedule is 2s, 4s, 8s, 16s, 32s. The 5-minute cap would only take effect if `WEBHOOK_MAX_RETRIES` is 9 or higher.
- Tests are in `tests/test_webhook_retry.py`.
