## Rotating staging API keys

Staging API keys expire every 90 days. The next expiry is 15 January 2027. Rotating the key restarts payments-api, and staging checkout fails for about 2 minutes while it restarts.

1. Post in #staging-status that you are rotating the staging key and that checkout will be down for about 2 minutes.
2. In the Vault UI, generate a new key under `secret/staging/payments`.
3. Run:

   ```
   ./scripts/rotate-key.sh staging
   ```

   The script installs the new key and restarts the payments-api service.

4. Wait about 2 minutes for the restart to finish before testing staging checkout.

Always generate a new key. Vault rejects a key that has been used before.
