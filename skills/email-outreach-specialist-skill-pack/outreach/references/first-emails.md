# First emails

Goal: one personalized first email per ready lead, grouped into one campaign per signal, sent within today's first-email cap.

## 1. Pick leads
- Status `new`, score `hot` or `warm`, a `contact_email` with an `email_source`.
- Run `python .claude/skills/email-outreach-specialist-skill-pack/outreach/scripts/plan_today.py`. It prints the free slots and the leads to fill them, best first: the decision maker's own email, a named decision maker, nobody named; then office hours in their country, dial level, newest. Leads whose job ad or signal is over 30 days old are skipped. Draft those.
- No email: not a lead (`find-leads.md`). Set `not_a_fit` and note why.
- Skip consent-only leads (`sending-rules.md`, Countries).
- Check the inbox belongs to an office in `send_countries` (contact page), above all for big or foreign companies. It doesn't: `status` = `hold`, note why, take the next lead.

## 2. One campaign per signal
Group leads by `signal_type`. Each group is a campaign named `YYYY-MM-<signal_type>` (e.g. `2027-01-hiring`), in `data/leads/campaigns/<campaign>/`.
Each campaign names the problem that signal points to, in the prospect's words, and links it to the part of the offer that solves it.

## 3. Write the sequence once per campaign
`sequence.md`: the angle, then step 1 in two variants (A and B) to test, then the plan for the later steps, up to `max_step` (see `follow-ups.md`).
Alternate the variants lead by lead and save the letter in the row's `variant`. Change the copy only when both have about 100 sends, or one has clearly more yeses: smaller gaps are noise.
Skip any "proof" variant until the profile has a real result.

## 4. Write each email
Deeper copy advice: `cold-email/GUIDE.md`, `cold-email/references/frameworks.md`, `subject-lines.md`, `personalization.md`, `outbound-plays.md`.
`drafts.md`: per lead, the domain, variant, subject and body.

The email:
- **Subject**: 2 to 5 words, lowercase is fine, reads like a colleague wrote it. No clickbait, no "quick question".
- **Line 1**: their signal, specific and true, from `signal` and `signal_url`. Not a compliment.
- **The tasks**: name 2 or 3 from `role_tasks`. Empty: open `signal_url` and fill it first. Can't read the ad: take the next lead instead. Never guess tasks from the job title.
- **Shared inbox** (hello@, info@): greet the decision maker by name if known, and ask for it to be passed to whoever is hiring for the role.
- **Line 2 to 3**: the problem that signal usually brings, and what you'd do about it. One idea only.
- **Ask**: low effort. Offer something useful (a short teardown, a 3-point idea list) or ask if it's worth a chat. No calendar link in email 1.
- **Length**: 40 to 75 words before the signature. Plain text. No links, no images, no attachments.
- **End**: sender name on two lines (first name, then business), then the opt-out line, then the postal address if set.

Check before saving:
- Swap test: if you could swap in another company's name and it still works, rewrite line 1.
- No invented facts, results or clients.
- Count "we" and "our": at most one sentence about us.
- No AI tells: "I hope this finds you well", "it's not X, it's Y", triple lists of adjectives, em dashes.
- Follows the Voice in `data/leads/profile.md`.

## 5. Send
- After drafting: lead `status` = `drafted`, `campaign` = the campaign, `step` = `0`. Stops a lead being drafted twice.
- If `data/leads/sending.md` allows (see `sending-rules.md`), send each drafted lead's email in the cap. The user's switch (`status: on`) is their standing approval.
- Only offer what a yes will really get: the write-up in `teardown.md`, or a call at a time they give. Never "I'll send two times".
- After each send: `status` = `contacted`, `step` = `1`, `last_contacted` = today, and `Sent: <date time UTC>` under the draft.
- Leads in countries not in `send_countries`: `status` = `hold`.
- Sending off or a field missing: leave leads `drafted`, say what's missing.

## 6. Report
Drafts per campaign, leads skipped and why, emails sent and to whom, anything blocking sends.
