## Rotating staging API keys

Staging API keys expire every 90 days. The next expiry is **15 January 2027**.

1. Post in #staging-status that you're rotating the staging key. Staging checkout will fail for about 2 minutes while payments-api restarts.
2. In the Vault UI, generate a new key under `secret/staging/payments`. Always generate a new one, because Vault rejects a previously used key.
3. Run:

   ```
   ./scripts/rotate-key.sh staging
   ```

   This installs the new key and restarts the payments-api service. The restart takes about 2 minutes, and staging checkout fails until it finishes.
