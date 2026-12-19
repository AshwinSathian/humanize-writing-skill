**Ledgerly 5.4: background sync**

Ledgerly now syncs in the background every 15 minutes, not only when you open the app, so your balances stay current across your devices.

When the same transaction is edited on two devices, the most recent edit wins. This works in most cases, but edits made offline for more than 72 hours may still need manual review.

A few limits:

- Attachments over 25 MB do not sync on mobile data. They wait for Wi-Fi.
- Background sync works only on iOS 17 or later and Android 13 or later.

This fixes ticket LG-1187, which dozens of you reported.
