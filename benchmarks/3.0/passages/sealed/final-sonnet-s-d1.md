## Rotating staging API keys

Staging keys expire every 90 days. The next expiry is 15 January 2027.

Rotating the key restarts `payments-api`, and staging checkout fails for about 2 minutes while it restarts.

1. Post in #staging-status that you are starting a rotation.
2. In the Vault UI, generate a new key under `secret/staging/payments`. Do not reuse an old key; Vault rejects it anyway.
3. Run `./scripts/rotate-key.sh staging`. The script installs the new key and restarts `payments-api`.
4. Wait for the restart to finish (about 2 minutes) before reporting the rotation as done.
