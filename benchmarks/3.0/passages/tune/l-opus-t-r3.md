**Ledgerly 5.4**

Ledgerly now syncs in the background every 15 minutes, so your balances stay current across devices even when you haven't opened the app. Before this release, sync only ran when you opened it. This fixes LG-1187, which dozens of you reported.

When the same transaction is edited on two devices, the most recent edit wins. If an edit was made while a device was offline for more than 72 hours, you may need to review it manually.

A few limits:

- Background sync requires iOS 17 or later, or Android 13 or later.
- Attachments over 25 MB don't sync over mobile data. They wait until you're on Wi-Fi.
