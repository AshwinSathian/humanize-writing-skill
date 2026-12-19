**Ledgerly 5.4: background sync**

Ledgerly now syncs in the background every 15 minutes, so your balances stay current without opening the app. Before 5.4, sync ran only when you opened it.

When the same transaction is edited on two devices, the most recent edit wins. If an edit was made offline for more than 72 hours, you may need to review it manually.

A few limits:

- Background sync requires iOS 17 or later, or Android 13 or later.
- Attachments over 25 MB don't sync over mobile data. They wait until you're on Wi-Fi.

This fixes LG-1187, which dozens of you reported. Thank you.
