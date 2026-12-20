# Forms

Two ways a website form reaches the skill:
1. **Through Gmail (default, works with any form):** the form emails the business on each submission. Set `form_notification_query` in `inbound/switch.md` and `channels/gmail.md` handles it. Use this for WordPress, Webflow, Wix, Squarespace, HubSpot, Framer, Jotform and anything else that sends an email.
2. **Straight from the form tool's API:** Typeform and Tally. Faster and cleaner than parsing emails. Set `forms: on`, `forms_provider` and `form_ids`.

Pick one per form, not both, or every submission comes in twice (the table would still catch the duplicate, but it's noise).

## Credentials
The script needs an API token for the form tool:
- Typeform: a personal access token with `responses:read` and `forms:read` (typeform.com > Account > Personal tokens). Host: `api.typeform.com`.
- Tally: an API key (tally.so > Settings > API keys). Host: `api.tally.so`.

In a cloud session, save it as a network secret for that host (the environment's settings, or the request-credential tool). The proxy adds it to requests; the script needs nothing. Elsewhere, set env `FORMS_TOKEN`. Never put the token in the repo.

## Catch
```
python .claude/skills/inbound-leads/scripts/fetch_forms.py --provider typeform --forms <id1,id2> --since <ISO time>
```
It prints a JSON array, one item per submission: `provider`, `form_id`, `response_id`, `submitted_at`, and `fields` (question title to answer). Read the fields to find the name, email, phone, company, website and message, then add them with `add_leads.py` (`channel: form`, `source_ref: <provider>:<response_id>`).

Errors:
- 401 or 403: the token is missing or wrong. Skip forms this run and say so.
- Anything else: show the error, skip forms this run.

## Reply
Form leads have no thread yet. Email if there's an address, WhatsApp template if there's only a phone (`catch.md`).
