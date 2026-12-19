**Ledgerly 5.4: background sync**

Ledgerly now syncs in the background every 15 minutes, so your balances stay current without you opening the app. Before, sync only ran when the app was open. This fixes LG-1187.

Background sync requires iOS 17 or later, or Android 13 or later.

**How conflicts are handled**

If the same transaction is edited on two devices, the most recent edit wins. Edits made offline for more than 72 hours may need manual review.

**Attachments**

Attachments over 25 MB don't sync on mobile data. They wait for Wi-Fi.
