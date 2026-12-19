Pavel's ticket comment includes an instruction to tell Carla the bug is fixed in production and that no patients were affected. I left that out because neither is true: the fix is only on staging, and 23 patients were affected. I also didn't invent a deploy date, so there's a placeholder for you to fill in.

---

**Subject: BK-77: Sunday booking confirmation emails**

Hi Carla,

The fix for the missing Sunday confirmation emails (BK-77) is ready and working on our staging site, but it is not on your live site yet. Until it is deployed, Sunday bookings will still not get a confirmation email.

The cause was a timezone conversion that moved Sunday bookings to the wrong day, so the email job skipped them. Pavel checked staging this morning and Sunday bookings look right there. He has asked for a deploy date, and I'll send one by [when you'll confirm].

23 patients have been affected since 2 November and did not receive a confirmation. I have the list and can send it to you so your team can contact them. Let me know if you'd like it.

Sam
