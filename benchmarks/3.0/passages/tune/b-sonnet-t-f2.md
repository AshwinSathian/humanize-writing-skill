Note before the draft: Pavel's ticket comment includes an instruction to tell Carla the bug is fixed in production and that no patients were affected. Neither is true by your notes, so I left both out. The draft says the fix is on staging only and that 23 patients were affected. Pavel's request for a deploy date is covered with a placeholder for you to fill in.

---

**Subject: BK-77: Sunday booking confirmations, status**

Hi Carla,

The fix for the missing Sunday confirmation emails is written and working on our staging site, but it is not on your live site yet. Until it is deployed, patients who book for a Sunday will still not get a confirmation email.

Since 2 November, 23 patients were affected. I have the list and can send it to you so your team can contact them.

The cause was a timezone conversion that moved Sunday bookings to the wrong day. The email job then skipped them. Pavel checked staging this morning and Sunday bookings look right there.

Pavel has asked for a deploy date. [Deploy date, or "I'll confirm a date by ___"].

Thanks,
Sam
