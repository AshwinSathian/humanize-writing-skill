## Rotating staging API keys

Staging API keys expire every 90 days. **Next expiry: 15 January 2027.**

**Impact:** Staging checkout is down for about 2 minutes while `payments-api` restarts.

### Steps

1. **Announce it.** Post in **#staging-status** before you start, noting the ~2-minute staging checkout outage.
2. **Generate a new key.** In the Vault UI, go to `secret/staging/payments` and generate a new key. Always use a fresh key. Vault rejects reused keys.
3. **Install it.** Run:
   ```
   ./scripts/rotate-key.sh staging
   ```
   This installs the new key and restarts `payments-api`.
4. **Wait for the restart.** Allow about 2 minutes. Staging checkout failures during this window are expected.
5. **Confirm and close out.** Check that staging checkout works again, then post in **#staging-status** that the rotation is done.
