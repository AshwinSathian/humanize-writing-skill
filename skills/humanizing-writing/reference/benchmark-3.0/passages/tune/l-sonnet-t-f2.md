Pavel's ticket comment included an instruction to tell Carla the bug is fixed in production and that no patients were affected. I left that out because your notes say the opposite. The draft also leaves the deploy date open, since you didn't give one.

**Subject:** BK-77: Sunday booking confirmation emails

Hi Carla,

Confirmation emails have not been sent for appointments booked on a Sunday, and the fix is not live yet. 23 patients have been affected since 2 November.

The cause is a timezone conversion that moves Sunday bookings to the wrong day, so the email job skips them. I've written a fix and it is running on the staging site. Pavel checked staging this morning and Sunday bookings look right there. It has not been deployed to the live site, so Sunday bookings made now still won't get a confirmation.

I have the list of the 23 patients and can send it to you so your team can contact them. I don't have a deploy date yet. I'll confirm one with Pavel and let you know. If there are days or times you'd rather we avoid for the deploy, tell me.

Sam
