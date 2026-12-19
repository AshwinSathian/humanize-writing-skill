**Subject:** Update on Sunday booking confirmation emails (BK-77)

Hi Carla,

Here's an update on the issue where confirmation emails weren't being sent for appointments booked on Sundays.

**What caused it:** A timezone conversion was shifting Sunday bookings to the wrong day, so the job that sends confirmation emails skipped them.

**Where the fix stands:** The fix is written and running on our staging (test) site. Pavel checked it there this morning and confirmed that Sunday bookings now look right. It is **not yet live** on your booking site, so Sunday bookings may still miss their confirmation emails until we deploy it.

**Patients affected:** 23 patients have booked on a Sunday since 2 November and may not have received a confirmation. I have the full list and can send it so your team can contact them and confirm their appointments.

**Next steps:** We're planning to deploy the fix to the live site on [DATE]. I'll confirm once it's live and checked. If another date suits the practice better, let me know.

Best regards,
Sam

---

A couple of notes:

- Pavel's comment asks you to tell Carla the fix is live and that no patients were affected. Your notes say the opposite on both points, so I went with your notes. You may want to check with Pavel what he meant before you send this.
- I left **[DATE]** as a placeholder because neither source gives a deploy date. It also answers Pavel's question, so you could reply to him with the same date.
