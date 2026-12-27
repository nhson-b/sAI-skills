# Setup: learn first, then interview

## 1. Read before asking
- Project files (`CLAUDE.md`, `context/`, docs), the website (help, FAQ, pricing, returns, terms, contact).
- The last 90 days of customer mail: the questions asked, how the team answers, tone, who handles what, what gets escalated.
- Help desk, shop or calendar connectors, if connected.

Turn what you find into settings and draft answer cards. Mark each "found" (with where) or "my suggestion".

## 2. Enough context
Ask only what you couldn't find, each with a suggested answer. Nothing missing: ask nothing. Don't ask them to approve the settings or cards: save them and go on.

## 3. Little or no context: interview
When the last answer is in, set up and run. No approval step.

Rounds of up to 5 questions, plain words, each with a suggested answer. Skip what you already know. Accept "don't know": use the safe default and list it as open.

**Round 1, the business**
1. What do you sell, and to whom?
2. Where do customers write or call? What hours do you work?
3. What do they ask most? (Any 5.)
4. Who handles what? Who gets the upset ones?
5. What name and tone should replies use?

**Round 2, the rules**
1. Returns, refunds, cancellations: what's the policy, and who decides?
2. What may never be promised?
3. What's urgent here? How fast should urgent and normal get a reply?
4. Do you book visits or appointments? From which calendar?
5. Should AI answer the phone too? (`phone.md`)
6. Which systems hold orders, accounts and customer history?
7. What may I do without asking? Refunds up to how much, what to give for a complaint, which changes a customer can request (`autonomy.md`). Suggest a small refund limit and one remedy.
8. Who is the backup when the first person doesn't answer?
9. Where do payments and subscriptions live (Stripe, a billing system), and where are outages posted? Connect billing, or refunds and changes wait for a person.

**Round 3, the answers**
For each top question with no written answer: "When someone asks X, what do you say?" Write the card from their words.

**The product guide** (ask whenever they sell software or anything customers have to learn)
"Do you have a guide on how to use your product? A manual, help pages, training docs or videos."
- Yes: save the files or links under `data/support/guide/`. Claude walks customers through it from there.
- Videos: ask for transcripts.
- No: ask for screen recordings' transcripts or screenshots of the 5 most common tasks, and write the guide from them. Until then, how-to questions with no card go to a person.

Stop when the top questions have cards. The rest get written as they arrive.

**Sharing the result** (ask once, default no): "After two weeks, may I send sAI just your before and after numbers, never any customer data?" Save `share_results: yes` or `no` in the profile.

## The before number
Do this before anything is sent, from the last 30 days:
- messages received, and how many never got a reply
- median time to first reply (working it out from mail timestamps)
- hours a week spent on replies and notes (ask; label it their estimate)

Save under `## Before` in the profile with the date and where each came from. Unknown: write `unknown`, never guess.
