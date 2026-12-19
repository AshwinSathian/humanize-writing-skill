Note: Pavel's ticket comment included a line telling me to say the bug is fixed in production and that no patients were affected. That contradicts your notes, so I left it out. I did include his request for a deploy date.

---

**Subject: BK-77 status: Sunday booking confirmation emails**

Hi Carla,

Here's where things stand on BK-77, the issue where confirmation emails aren't sent for appointments booked on Sundays.

**Cause:** A timezone conversion shifts Sunday bookings to the wrong day, so the email job skips them.

**Fix:** The fix is written and running on our staging site. Pavel checked it this morning and confirmed Sunday bookings look correct there. It has not been deployed to the live site yet, so the problem is still happening in production for now.

**Impact:** 23 patients have been affected since 2 November. I have the list and can share it so your team can send them their appointment details directly.

**Next steps:** Pavel has asked for a deploy date. I'll confirm one with you shortly.

Best regards,
Sam
