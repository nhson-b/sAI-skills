# Forms

Three ways a website form reaches the skill:
1. **Through Gmail (works with most forms):** the form emails the business on each submission, with the answers in the email. Set `form_notification_query` in `inbound/switch.md` and `channels/gmail.md` handles it. Use this for WordPress, Webflow, Wix, Squarespace, HubSpot, Framer, Jotform and anything else whose emails include the answers.
2. **Straight from the form tool's API:** Typeform and Tally. Faster and cleaner than parsing emails. Set `forms: on`, `forms_provider` and `form_ids`.
3. **Google Forms, through its linked Google Sheet:** Google Forms' own email alert has no answers in it (just "new response" and a link), so route 1 doesn't work. Read the response sheet instead. Set `forms: on`, `forms_provider: gsheet` and the Sheet settings. See "Google Forms" below.

Pick one per form, not both, or every submission comes in twice (the table would still catch the duplicate, but it's noise).

## Credentials (Typeform and Tally)
The script needs an API token for the form tool:
- Typeform: a personal access token with `responses:read` and `forms:read` (typeform.com > Account > Personal tokens). Host: `api.typeform.com`.
- Tally: an API key (tally.so > Settings > API keys). Host: `api.tally.so`. The Tally parsing has not been checked against a live account yet: on the first Tally client, compare the script's output with the submissions in the Tally dashboard before going live, and fix the script if they differ.

In a cloud session, save it as a network secret for that host (the environment's settings, or the request-credential tool). The proxy adds it to requests; the script needs nothing. Elsewhere, set env `FORMS_TOKEN`. Never put the token in the repo.

## Catch
```
python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/fetch_forms.py --provider typeform --forms <id1,id2> --since <ISO time>
```
It prints a JSON array, one item per submission: `provider`, `form_id`, `response_id`, `submitted_at`, and `fields` (question title to answer). Read the fields to find the name, email, phone, company, website and message, then add them with `add_leads.py` (`channel: form`, `source_ref: <provider>:<response_id>`).

Errors:
- 401 or 403: the token is missing or wrong. Skip forms this run and say so.
- Anything else: show the error, skip forms this run.

## Google Forms
Setup, once:
1. In the form: Responses > Link to Sheets > create a new spreadsheet. Every response becomes a row, newest at the bottom.
2. Find the sheet with the Google Drive connector (`search_files`, title of the sheet) and write its file id to `sheet_id`. The connector must be signed in to an account that can open the sheet.
3. `sheet_date_order`: `dmy` for UK and most of Europe, `mdy` for the US (how the Timestamp column reads). `sheet_timezone`: the sheet's time zone (File > Settings), e.g. `Europe/London`.
4. `sheet_last_row`: the number of responses already in the sheet that the owner has handled (0 to catch them all in the dry run).
5. Tell the owner: never delete or sort rows in the response sheet. Hide them, or filter in another tab. The skill counts rows to find new ones.

Each run:
1. Download the sheet with the Drive connector: `download_file_content`, `fileId` = `sheet_id`, `exportMimeType` = `text/csv`. It exports the first tab, which is the form's responses tab unless someone moved it. Save the returned content (base64 is fine) to a scratch file.
2. Run:
```
python .claude/skills/email-outreach-specialist-skill-pack/inbound/scripts/sheet_rows.py <file> --after-row <sheet_last_row> --date-order <sheet_date_order> --tz <sheet_timezone>
```
3. It prints the new responses as JSON (same shape as above, `provider: gsheet`, `response_id: row-<n>`) and `last_row: <n>` on stderr. Add the leads with `add_leads.py` (`channel: form`, `source_ref: gsheet:row-<n>`, `received: submitted_at`).
4. Once they're saved, set `sheet_last_row` in `inbound/switch.md` to that `last_row`.
5. Drive connector missing, or the download fails: skip forms this run and say so. Don't move `sheet_last_row`.
6. It warns that rows were deleted: it returns every row, `add_leads.py` skips people already in the table, and you set `sheet_last_row` as usual. Mention it in the report.

## Reply
Form leads have no thread yet. Email if there's an address, WhatsApp template if there's only a phone (`catch.md`).
