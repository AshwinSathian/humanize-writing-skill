Subject: BK-77 Update: Sunday booking confirmation emails

Hi Carla,

Here's an update on BK-77, the issue where confirmation emails weren't being sent for appointments booked on Sundays.

**Cause:** A timezone conversion was moving Sunday bookings to the wrong day, so the email job skipped them.

**Status:** The fix is written and running on our staging site, where Sunday bookings are working correctly. It is not yet deployed to the live site, so the issue is still present in production. I'll confirm a deploy date once it's scheduled, and I'll let you know as soon as it's live.

**Impact:** 23 patients booked Sunday appointments since 2 November and did not receive a confirmation email. I have the list of affected patients and can send it to you. You may want to contact them directly to confirm their appointments.

I'll follow up with you once the fix is deployed.

Best,
Sam
