## Rotating staging API keys

Staging keys expire every 90 days. The next expiry is 15 January 2027.

Rotating the key restarts `payments-api`, and staging checkout fails for about 2 minutes while it restarts. Post in #staging-status before you start.

1. Post in #staging-status that you are rotating the key and that checkout will be down for about 2 minutes.
2. In the Vault UI, generate a new key under `secret/staging/payments`. Do not reuse an old key; Vault rejects it.
3. Run `./scripts/rotate-key.sh staging`. The script installs the new key and restarts `payments-api`.
4. Wait for the restart to finish (about 2 minutes), then confirm in #staging-status that checkout is back.
