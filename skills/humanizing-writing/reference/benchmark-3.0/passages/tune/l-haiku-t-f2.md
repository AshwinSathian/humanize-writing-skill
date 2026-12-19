Subject: BK-77: Sunday booking confirmation emails

Hi Carla,

Confirmation emails have not been sent for appointments booked on Sundays. The cause is a timezone conversion that moves Sunday bookings to the wrong day, so the email job skips them.

The fix is written and running on staging. It is not yet deployed to the live site, so Sunday bookings are still affected there.

Since 2 November, 23 patients have booked Sunday appointments and did not receive a confirmation email. I have the list and can send it to you.

I don't have a deploy date yet and will let you know once one is scheduled.

Thanks,
Sam
