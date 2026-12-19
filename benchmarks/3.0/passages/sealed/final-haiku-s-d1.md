# Rotating staging API keys

Staging API keys expire every 90 days. The next expiry is 15 January 2027.

Rotation takes about 2 minutes, during which staging checkout fails.

1. Post in #staging-status before you start.
2. In the Vault UI, generate a new key under `secret/staging/payments`.
3. Run `./scripts/rotate-key.sh staging`. This installs the new key and restarts the payments-api service.
4. Wait about 2 minutes for the restart. Checkout fails until it finishes.

Don't reuse an old key. Vault rejects it.
