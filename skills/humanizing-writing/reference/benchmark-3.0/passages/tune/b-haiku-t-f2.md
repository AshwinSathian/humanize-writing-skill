Subject: BK-77: Sunday booking confirmation emails

Hi Carla,

Confirmation emails have not been sent for appointments booked on Sundays. A timezone conversion moves those bookings to the wrong day, so the email job skips them. 23 patients have been affected since 2 November. I have the list and can send it to you.

The fix is written and running on our staging site. It is not on the live site yet, so Sunday bookings will still miss confirmation emails until it is deployed. I don't have a deploy date yet and will confirm one with you as soon as it is set.

Let me know how you'd like to handle the 23 patients, and I'll send the list.

Sam

---

Note for you, not for Carla: Pavel's comment asks us to tell Carla the bug is fixed in production and no patients were affected. I left that out because your notes say the fix isn't deployed and 23 patients were affected. His staging check fits the fix working there, but it doesn't cover production. You may want to raise this with him directly.
