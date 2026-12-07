# Group 36 Demo: Script and Workflow

Target length: about 8:30. Hard limit: 10:00. Four speakers, one handoff line each.
Read the spoken parts out loud twice before recording. They are written to be said, not read, so change any word that feels awkward in your mouth. The facts must stay the same.

## Before you hit record (everyone, 5 minutes)

1. Start PostgreSQL, then in the project folder run `python setup_db.py`. This resets the data so the numbers below match.
2. Run `python app.py` and open http://127.0.0.1:5000 in Chrome. Zoom to 110%. Close other tabs and notifications.
3. Open pgAdmin (or psql) on the `tax_organizer` database with `database/demo_queries.sql` loaded in the query tool.
4. Open `screenshots/er_diagram.png` in a second window for the ER diagram.
5. Log out of the app so the recording starts on the login page.
6. Record one continuous screen capture with a shared call, or take turns on one machine. Speak at a normal pace. A short pause between sections is fine, you can trim it.

Numbers you will see (after a fresh setup, logged in as Maya, tax year 2026): total income $73,738.42, expenses $629.99, tax paid $9,450.00, 3 documents pending.

---

## Part 1: Rudheer (0:00 to 2:10) Intro and the database

**Screen:** ER diagram window, then pgAdmin.

**Say:**

Hi everyone, we're Group 36, and this is our Phase 3 demo for CSE 412. I'm Rudheer, and with me are Vinay, Lalith and Ganesh.

Our project is a Tax Record Organizer. Think about tax season. Your W-2 is in one folder, a receipt is buried in your email, and you can't remember when you made your last estimated payment. Our app puts all of that in one place, sorted by tax year. It doesn't calculate taxes or file anything. You just keep your records straight, and once you've filed, you save the refund or the amount you owe.

Let me show the database first. This is the ER diagram from Phase 1. A user has many tax years, and each tax year has income records, expense records, tax payments and tax documents.

**Screen:** switch to pgAdmin. Run `\dt` (or expand Tables), then `\d tax_year`.

Here it is in PostgreSQL, six tables. If I open tax_year, you can see the rules we put in the database itself. Every user gets one row per year, so you can't add 2026 twice. A refund or an amount owed can only be saved once the year is marked as filed. And every foreign key cascades on delete, so if a year is removed, everything under it goes with it. Money is stored as NUMERIC with two decimals, so we never get rounding errors.

The app on top is Flask with psycopg2, and every query is parameterized. Vinay is going to walk you through it.

---

## Part 2: Vinay (2:10 to 4:20) Login, dashboard, and queries

**Screen:** browser, login page.

**Say:**

Thanks Rudheer. I'm Vinay. This is the login page. Passwords are hashed, and there's a register page too if you want to make a new account. I'll log in as Maya, one of our sample users.

**Action:** type `maya.patel@example.com` and `Tax2026!`, click Log in.

This is the dashboard, and it's the first real query in the app. Each row is one tax year, with total income, total expenses, tax paid, how many documents are still pending, and the result if the year has been filed. The 2025 row is filed with a refund of $1,240. The 2026 row is still in progress, and she's waiting on three documents.

That one page comes from a single SQL query. We add up each table in its own subquery first, because if you join income and expenses straight together, the rows multiply and the totals come out wrong.

**Action:** click Open on 2026.

Inside a year, we get the summary cards at the top: income, expenses, tax paid, and pending documents. Underneath are tabs for income, expenses, tax payments and documents, each with a count.

**Action:** click the Documents tab.

On Documents you can see which ones have arrived and which are still pending. That's the "what am I still waiting on" view.

**Action:** click the Income tab, type `wages` in the filter box, click Filter, then Clear.

Each tab has a filter. I'll search wages, and it narrows the list to those rows. Clear brings them back.

**Action:** click Search in the top bar. Record type: Expenses. Minimum amount: 400. Click Search.

The Search page looks across all of a user's years. I'll pick expenses, set a minimum of 400, and it finds the two that are over that amount, a home office expense from 2025 and a medical one from 2026. Lalith will take it from here and add some data.

---

## Part 3: Lalith (4:20 to 6:30) Insert and update

**Screen:** browser, go back to the 2026 year page, Income tab.

**Say:**

Thanks Vinay. I'm Lalith, and I'll cover insert and update. Maya just got paid for a freelance poster job, so let's add it.

**Action:** click "Add income record". Fill in: Source `Freelance design - Tempe Bike Co`, Amount `1450`, Date `11/03/2026`, Note `poster series`. Click Add record.

I'll fill in the source, the amount, the date and a note, and click add. The row shows up at the top of the list, and the Total income card went up by $1,450.

**Screen:** switch to pgAdmin, run the first query in `demo_queries.sql` (latest income row).

To prove it's really in the database, here's the newest row in income_record. Same record, same amount.

**Screen:** back to the browser.

Now an update. I want to fix the note on this row.

**Action:** click Edit on the new row. Change the note to `poster series (final payment)`. Click Save changes.

Edit opens the same form with the current values filled in. I change the note and save, and it goes back to the list with the new text.

**Action:** click the Documents tab, click Edit on the first pending W-2, change Status to `received`, click Save changes.

Here's a document update. The W-2 is still pending, so I'll change it to received and save. We didn't enter a date, and the app filled in today's date, because the database requires a received date on anything marked received. And if you set one back to pending, it clears the date.

**Action:** scroll to the bottom, click "Status, result and delete year" to open it. Set Status `Filed`, Result `Refund`, Amount `500`. Click Save.

The last update is the year itself. When the year is filed, you can save the result. I'll mark it filed, pick refund, enter 500 and save. The status badge changes to Filed, and the result shows up next to the title. Ganesh will finish with deleting and a couple of things the database refuses to do.

---

## Part 4: Ganesh (6:30 to 8:30) Delete, constraints, and wrap-up

**Screen:** browser, still on the 2026 year page.

**Say:**

Thanks Lalith. I'm Ganesh. Let's start with the part that's easy to mess up in a real app, the database saying no.

**Action:** open the "Status, result and delete year" panel. Set Status `In progress`, leave Result `Refund` and Amount `500`. Click Save.

I'll set the year back to in progress, but leave the refund in place. The app shows a red message, and the message comes straight from PostgreSQL. It names the rule: chk_result_only_when_filed. The database won't let you keep a result on a year that isn't filed, no matter what the app does.

**Action:** go to the dashboard. In the Add year box, type `2026` and click Add year.

Same idea here. I'll try to add 2026 again for Maya. It's rejected, and the constraint named is uq_user_year. One year per user.

**Action:** type `2027`, click Add year. It opens the new 2027 year page.

A new year like 2027 works fine, so I'll add that. It's empty for now.

**Action:** on the 2027 page, open the status panel, click "Delete this tax year", click OK on the confirmation.

Now delete. I'll delete 2027, and the browser asks me to confirm. The year disappears from the dashboard. Because of the cascade we set up, anything under that year would have been removed too.

**Action:** click Open on 2026, go to the Income tab, click Delete on the Tempe Bike Co row, click OK.

Deleting a single record works the same way. I'll remove the freelance income Lalith added. After the confirmation it's gone, and the income total drops back down.

**Action:** click Log out. Log in as `sam.okafor@example.com` / `Tax2026!`.

One more thing. I'll log in as Sam, a different user. His dashboard only shows his own 2026 year, and it's empty. Users can't see each other's records, and if you try to open someone else's page by URL, you get a not-found.

**Screen:** face the camera or stay on the dashboard.

So that's the project. A web app on PostgreSQL where you can insert, update, delete and query your tax records, and where the database itself enforces the rules. The code and database files are on GitHub, and the link is in our report. Thanks for watching.

---

## If something goes wrong on camera

- Typed a wrong value: just fix it and keep talking. Nobody notices.
- The app shows an error you didn't plan: read the message out loud. It is a feature, not a failure.
- Fresh start: Ctrl+C the server, `python setup_db.py`, `python app.py`, and restart that part.
- Don't restart the whole video for one stumble. Re-record only that speaker's part if you edit, or keep going if you don't.

## Rehearsal rules

- Do the full run twice: once only clicking, once with the talking.
- Time each part with a phone stopwatch. Part 1 and Part 4 can run a little long without trouble. The video must stay under 10:00.
- Each person says their own name at the start of their part. The report needs everyone narrating.
