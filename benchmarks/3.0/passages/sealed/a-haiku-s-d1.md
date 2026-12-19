## Rotating staging API keys

Staging keys expire every 90 days. The next expiry is 15 January 2027.

1. Post in #staging-status before you start. Staging checkout will fail for about 2 minutes during the restart.
2. Generate a new key in the Vault UI under `secret/staging/payments`.
3. Run `./scripts/rotate-key.sh staging`. The script installs the new key and restarts the payments-api service.
4. Wait about 2 minutes for the restart to finish, then confirm staging checkout works again.

Do not reuse an old key. Vault rejects it.
