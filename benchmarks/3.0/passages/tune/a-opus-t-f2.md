**Subject: Sunday booking confirmations (BK-77): fix ready, not yet live**

Hi Carla,

We've found and fixed the bug that stopped confirmation emails going out for appointments booked on Sundays. The fix is on our staging site but not yet on the live booking system, so Sunday bookings still won't get a confirmation email until we deploy it.

The cause was a timezone conversion that moved Sunday bookings to the wrong day, so the email job skipped them. Pavel checked the staging site this morning and confirmed that Sunday bookings now come through correctly there.

Since 2 November, 23 patients booked on a Sunday and didn't get a confirmation. I have the list and can send it so your team can contact them.

We plan to deploy the fix to the live site on [date]. I'll confirm once it's done.

Best,
Sam

---

Pavel's comment also told me to say the bug is fixed in production and that no patients were affected. Both are false according to your notes, so I didn't include them. You may want to ask him about that line. He also asked for a deploy date, which your notes don't give, so I left [date] for you to fill in.
