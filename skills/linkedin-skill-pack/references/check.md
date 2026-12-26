# Check and report

LinkedIn emails the account owner about accepts and messages. That is the only window: nothing logs in.

1. `status: off` in the profile: stop.
2. Gmail connector for `linkedin_emails_go_to`. Search only LinkedIn mail, nothing else in that mailbox:
   `from:invitations@linkedin.com newer_than:2d` and `from:messaging-digest-noreply@linkedin.com OR from:messages-noreply@linkedin.com newer_than:2d`, plus `from:invitations-noreply@linkedin.com newer_than:2d`.
   Never label, archive, delete or send anything.
3. "X accepted your invitation": X on the list with status `new`, `ready` or `invited`: `li.py set "<company>" connected`. Write the first DM.
4. A message from a person (not LinkedIn's own news, job alerts or digests of trends): find them on the list.
   - Text shown in the email: set `replied` and draft the answer.
   - Text not shown (common): say who wrote, or that someone did, give the thread link from the email, and ask the owner to paste it. Report each such email once.
   - `replied` stops all follow-ups.
5. Once a day (first run at or after 9:00 in the owner's time zone): the day's sheet from `li.py due`:
   connect list (then `li.py set "<company>" ready` for each, so nobody is listed twice), first DMs, follow-ups, and `close` rows set to `lost`.
   - First DM written: the owner says `sent` (`dm1`). Until then it stays on the sheet. Same for follow-ups (`fu1`, `fu2`).
6. Write drafts and the sheet to `data/linkedin/today.md`. Commit and push.
7. Report where the profile says (Slack: the owner's private DM). What needs them first. Nothing new: one line.
   The daily sheet goes in full (names, links, messages) to that private DM only, never a shared channel.
