Subject: BK-77: Sunday booking confirmation emails

Hi Carla,

Confirmation emails are not being sent for appointments booked on Sundays. The cause is a timezone conversion that moves Sunday bookings to the wrong day, so the email job skips them. The fix is written and running on our staging site, and Pavel confirmed Sunday bookings look correct there. It is not on the live site yet, so Sunday bookings are still affected until it is deployed. I'll confirm a deploy date once it is scheduled.

Since 2 November, 23 patients booked on Sundays did not receive a confirmation email. I'm attaching the list so your team can decide whether to contact them.

Sam
