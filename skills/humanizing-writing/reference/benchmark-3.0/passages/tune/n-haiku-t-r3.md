## 5.4

Sync has been reworked.

- **Background sync every 15 minutes.** Ledgerly now syncs in the background, not just when you open the app, so balances stay current.
- **Conflict handling.** If the same transaction is edited on two devices, the most recent edit is kept. In rare cases where a device was offline for more than 72 hours, you may need to review the edit manually.
- **Large attachments on mobile data.** Attachments over 25 MB wait for Wi-Fi before syncing.
- **Requirements.** Background sync requires iOS 17 or later, or Android 13 or later.

This release fixes LG-1187, which many of you reported. Thanks for the detailed reports.
