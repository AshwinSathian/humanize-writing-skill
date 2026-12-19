## Rotating staging API keys

Staging API keys expire every 90 days. The next expiry is **15 January 2027**.

**Heads up:** the restart takes about 2 minutes, and staging checkout fails during that window.

### Steps

1. Post in **#staging-status** that you are about to rotate the key. Do this before you start.
2. In the Vault UI, generate a new key under `secret/staging/payments`.
3. Run the rotation script:
   ```
   ./scripts/rotate-key.sh staging
   ```
   This installs the new key and restarts the `payments-api` service.
4. Wait for the restart to finish (about 2 minutes), then confirm checkout on staging works again.
5. Post in **#staging-status** that the rotation is complete.

### Notes

- Do not reuse an old key. Vault rejects old keys anyway.
