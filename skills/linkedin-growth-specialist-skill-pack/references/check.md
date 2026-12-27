# Check and report

LinkedIn emails the account owner about accepts and messages. That is the only window: nothing logs in.

1. `git pull` first. `status: off` in the profile: stop.
2. Gmail connector for `linkedin_emails_go_to` (not connected: skip steps 2 to 4 and say so once a day). Search only LinkedIn mail, nothing else in that mailbox:
   `from:invitations@linkedin.com newer_than:2d` and `from:messaging-digest-noreply@linkedin.com OR from:messages-noreply@linkedin.com newer_than:2d`, plus `from:invitations-noreply@linkedin.com newer_than:2d`.
   Never label, archive, delete or send anything.
3. "X accepted your invitation": X on the list with status `new`, `ready` or `invited`: `li.py set "<company>" connected`. Write the first DM.
4. A message from a person (not LinkedIn's own news, job alerts or digests of trends): find them on the list.
   - Text shown in the email: set `replied` and draft the answer.
   - Text not shown (common): say who wrote, or that someone did, give the thread link from the email, and ask the owner to paste it. Report each such email once.
   - `replied` stops all follow-ups.
   - Likes and comments on the owner's posts (`from:notifications-noreply@linkedin.com newer_than:2d`): for each new named person, post one opener in `list_channel`, per `messages.md`, "Connect with people who engage". No name in the email: give the post link and ask who it was. Never log in to find out.
5. The owner's replies: read `list_channel` since the time saved in `data/linkedin/channel_ts.txt` (no file: the last 24 hours). Only messages from the owner count. Then save the newest time there.
   - `sent 1-20` (also `sent 1-20,25`, `sent all`): `li.py sent "1-20"` for connect requests on the newest sheet (`--sheet <date>` for an older one).
   - `dm <name>` / `fu <name>` / `replied <name>` / `no <name>`: `li.py set "<name>" dm1` / `fu1` (or `fu2` after `fu1`) / `replied` / `do_not_contact`.
   - A bare `sent` under a follow-up list means every item on it.
6. `list_per_day: 0` (posts only): skip the lists. The day's two lists, once, on the first run at or after 9:00 in the owner's time zone:
   - `li.py import <the email lead list>` if the profile names one, then `li.py profiles` (LinkedIn links from each company's own site and company page).
   - Research the day's picks before the sheet (`find-leads.md`, "Research the picks"), then `li.py profiles` again.
   - `automatable_min` set in the profile: open the job ads of new leads, count the duties AI can do, `li.py score "<company>" <percent>`, until at least that many are 70 or more.
   - `li.py followups --date <today> --out <temp folder>`, then `li.py sheet --date <today> --out <temp folder>`. The sheet picks `list_per_day` new leads, numbers them, marks them ready and writes `data/linkedin/today.md`.
   - Post to `list_channel`: each `followups-*.md` file first, then each `sheet-*.md` file, one Slack message per file, the text unchanged. Already posted today (look in the channel): don't post again.
   - Fewer leads than `list_per_day`: say how many and why.
   - `close` rows from `li.py due`: set to `lost`.
   - `posts` not `off`: write and schedule today's posts as `posts/GUIDE.md` says.
7. An accept or a message found between sheets: post that one DM or draft to `list_channel`.
8. Commit and push `data/linkedin/`.
9. Report where the profile says: what needs the owner first, in 1 to 4 lines. The lists themselves go only to `list_channel` (no list channel: the owner's private DM). Nothing new: one line. Today's connects, DMs or follow-ups not marked done yet: say how many are waiting, never "nothing needs you".
