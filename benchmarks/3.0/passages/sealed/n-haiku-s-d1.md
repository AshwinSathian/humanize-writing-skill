# Rotating staging API keys

Staging keys expire every 90 days. The next expiry is **15 January 2027**.

**Impact:** Staging checkout fails for about 2 minutes while payments-api restarts. Plan accordingly.

**Steps**

1. Post in #staging-status before you start.
2. In the Vault UI, generate a new key at `secret/staging/payments`.
3. Run the rotation script:
   ```
   ./scripts/rotate-key.sh staging
   ```
   The script installs the new key and restarts the payments-api service.
4. Wait about 2 minutes for the restart to finish, then confirm staging checkout works.

**Do not reuse an old key.** Vault rejects it.

*Note: the rotation script is written in Perl (originally from 2019).*
