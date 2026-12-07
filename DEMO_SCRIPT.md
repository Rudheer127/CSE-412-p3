# Demo video script (target 8-9 min, max 10). Four speakers, ~2 min each.
Before recording: `python setup_db.py` (fresh data), `python app.py`, open http://127.0.0.1:5000, browser zoom ~110%, pgAdmin/psql open on `tax_organizer`.

## 1. Vinay (0:00-2:00) Intro + database
- App purpose: one place for a person's yearly income, expenses, tax payments, documents. Does not calculate or file taxes.
- Show ER diagram, then pgAdmin: `\dt`, `\d tax_year` (UNIQUE(user_id, tax_year), CHECKs, ON DELETE CASCADE).
- Mention stack: Flask, PostgreSQL, psycopg2, parameterized SQL.

## 2. Rudheer (2:00-4:00) Login + Query
- Log in as maya.patel@example.com / Tax2026!. Show register page briefly (do not submit).
- Dashboard: explain it is one aggregate query (separate subqueries per table so joins do not multiply rows). Compare a total with `SELECT SUM(amount) ...` in pgAdmin.
- Open 2026: summary cards, tabs, Documents tab (pending vs received).
- Query: filter Income by "wages"; then Search page: Expenses, min amount 500.

## 3. Ganesh (4:00-6:30) Insert + Update
- Income tab -> Add income record: "Freelance design - Tempe Bike Co", 1450, 2026-11-03. Show row appears and the Total income card rises. Run `SELECT * FROM income_record ORDER BY income_id DESC LIMIT 1;` in pgAdmin.
- Edit that record (change note). Show change in pgAdmin.
- Documents tab: edit a pending W-2 to received (date auto-filled).
- Open Marcus? No: stay as Maya. Status panel: set Filed with Refund 500 -> works; then set back to In progress with a result -> database rejects (chk_result_only_when_filed).

## 4. Lalith (6:30-8:30) Delete + constraints + wrap up
- Delete the Tempe record (confirm dialog); total drops back.
- Expenses tab: try amount -50 (remove browser min if needed, or type 0) -> red message with constraint name expense_record_amount_check.
- Dashboard: add year 2027, open it, delete it -> cascade (mention ON DELETE CASCADE).
- Log out, log in as sam.okafor@example.com: show empty year; mention users only see their own data.
- Close: GitHub repo + manual links, thanks.

## Rehearsal checklist
- [ ] Fresh `setup_db.py` right before the real take
- [ ] Each person says their own name at the start of their part
- [ ] Total length under 10:00 (YouTube public or unlisted)
- [ ] Paste the YouTube link into build_manual.py CONFIG, then run `python build_manual.py`
