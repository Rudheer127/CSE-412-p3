import html
P=[
("Part 1 · Rudheer · 0:00–2:10 · Intro and database",[
("Window: ER diagram (er_diagram.png). Start recording.",
 "Hi everyone, we're Group 36, and this is our Phase 3 demo for CSE 412. I'm Rudheer, and with me are Vinay, Lalith and Ganesh.<br><br>Our project is a Tax Record Organizer. Think about tax season. Your W-2 is in one folder, a receipt is buried in your email, and you can't remember when you made your last estimated payment. Our app puts all of that in one place, sorted by tax year. It doesn't calculate taxes or file anything. You just keep your records straight, and once you've filed, you save the refund or the amount you owe."),
("Stay on the diagram. Move the mouse along the lines from user to tax year to the four record tables.",
 "Let me show the database first. This is the ER diagram from Phase 1. A user has many tax years, and each tax year has income records, expense records, tax payments and tax documents."),
("Alt+Tab to pgAdmin, Tab A. Select the first query, press F5. Six table names appear.",
 "Here it is in PostgreSQL, six tables."),
("Select the second query, press F5. Point at the unique, check and foreign-key rows.",
 "If I open tax_year, you can see the rules we put in the database itself. Every user gets one row per year, so you can't add 2026 twice. A refund or an amount owed can only be saved once the year is marked as filed. And every foreign key cascades on delete, so if a year is removed, everything under it goes with it. Money is stored as NUMERIC with two decimals, so we never get rounding errors."),
("Stay on pgAdmin.",
 "The app on top is Flask with psycopg2, and every query is parameterized. Vinay is going to walk you through it."),
]),
("Part 2 · Vinay · 2:10–4:20 · Login, dashboard, queries",[
("Alt+Tab to Chrome, login page.",
 "Thanks Rudheer. I'm Vinay. This is the login page. Passwords are hashed, and there's a register page too if you want to make a new account. I'll log in as Maya, one of our sample users."),
("Type maya.patel@example.com and Tax2026!, click Log in. Dashboard opens.",
 "This is the dashboard, and it's the first real query in the app. Each row is one tax year, with total income, total expenses, tax paid, how many documents are still pending, and the result if the year has been filed. The 2025 row is filed with a refund of $1,240. The 2026 row is still in progress, and she's waiting on three documents."),
("Point at the 2026 row ($73,738.42 / $629.99 / $9,450.00 / 3), then the 2025 row.",
 "That one page comes from a single SQL query. We add up each table in its own subquery first, because if you join income and expenses straight together, the rows multiply and the totals come out wrong."),
("Click Open on the 2026 row. Point at the four cards, then the tabs.",
 "Inside a year, we get the summary cards at the top: income, expenses, tax paid, and pending documents. Underneath are tabs for income, expenses, tax payments and documents, each with a count."),
("Click the Documents tab.",
 "On Documents you can see which ones have arrived and which are still pending. That's the \"what am I still waiting on\" view."),
("Click the Income tab. Type wages in the filter box, click Filter, then Clear.",
 "Each tab has a filter. I'll search wages, and it narrows the list to those rows. Clear brings them back."),
("Click Search in the top bar. Record type: Expenses. Type 400 in the Min amount box (not Keyword). Click Search. Two results appear.",
 "The Search page looks across all of a user's years. I'll pick expenses, set a minimum of 400, and it finds the two that are over that amount, a home office expense from 2025 and a medical one from 2026. Lalith will take it from here and add some data."),
]),
("Part 3 · Lalith · 4:20–6:30 · Insert and update",[
("Go to Dashboard, click Open on 2026, make sure the Income tab is selected.",
 "Thanks Vinay. I'm Lalith, and I'll cover insert and update. Maya just got paid for a freelance poster job, so let's add it."),
("Click Add income record. Source: Freelance design - Tempe Bike Co. Amount: 1450. Date: 11/03/2026. Note: poster series. Click Add record.",
 "I'll fill in the source, the amount, the date and a note, and click add. The row shows up at the top of the list, and the Total income card went up by $1,450."),
("Point at the new row and the total ($75,188.42). Alt+Tab to pgAdmin, Tab B, press F5.",
 "To prove it's really in the database, here's the newest row in income_record. Same record, same amount."),
("Alt+Tab back to Chrome. Click Edit on the new row. Change the note to: poster series (final payment). Click Save changes.",
 "Now an update. I want to fix the note on this row. Edit opens the same form with the current values filled in. I change the note and save, and it goes back to the list with the new text."),
("Click the Documents tab. Click Edit on the first pending W-2. Set Status to received. Leave the date empty. Click Save changes.",
 "Here's a document update. The W-2 is still pending, so I'll change it to received and save. We didn't enter a date, and the app filled in today's date, because the database requires a received date on anything marked received. And if you set one back to pending, it clears the date."),
("Scroll to the bottom. Click Status, result and delete year. Status: Filed. Result: Refund. Amount: 500. Click Save.",
 "The last update is the year itself. When the year is filed, you can save the result. I'll mark it filed, pick refund, enter 500 and save. The status badge changes to Filed, and the result shows up next to the title. Ganesh will finish with deleting and a couple of things the database refuses to do."),
]),
("Part 4 · Ganesh · 6:30–8:30 · Delete, constraints, wrap-up",[
("Still on the 2026 page. Open the Status, result and delete year panel. Status: In progress. Leave Result Refund and Amount 500. Click Save. Red error appears.",
 "Thanks Lalith. I'm Ganesh. Let's start with the part that's easy to mess up in a real app, the database saying no. I'll set the year back to in progress, but leave the refund in place. The app shows a red message, and the message comes straight from PostgreSQL. It names the rule: chk_result_only_when_filed. The database won't let you keep a result on a year that isn't filed, no matter what the app does."),
("Go to Dashboard. Type 2026 in the Add year box. Click Add year. Red error appears.",
 "Same idea here. I'll try to add 2026 again for Maya. It's rejected, and the constraint named is uq_user_year. One year per user."),
("Type 2027, click Add year. The empty 2027 page opens.",
 "A new year like 2027 works fine, so I'll add that. It's empty for now."),
("On the 2027 page open the status panel. Click Delete this tax year. Click OK. Dashboard shows no 2027.",
 "Now delete. I'll delete 2027, and the browser asks me to confirm. The year disappears from the dashboard. Because of the cascade we set up, anything under that year would have been removed too."),
("Click Open on 2026, Income tab. Click Delete on the Tempe Bike Co row. Click OK. Total returns to $73,738.42.",
 "Deleting a single record works the same way. I'll remove the freelance income Lalith added. After the confirmation it's gone, and the income total drops back down."),
("Click Log out. Log in as sam.okafor@example.com / Tax2026!. Only his empty 2026 year shows. (Optional step: skip it to stay on one login.)",
 "One more thing. I'll log in as Sam, a different user. His dashboard only shows his own 2026 year, and it's empty. Users can't see each other's records, and if you try to open someone else's page by URL, you get a not-found."),
("Stay on the dashboard, or face the camera. Stop recording.",
 "So that's the project. A web app on PostgreSQL where you can insert, update, delete and query your tax records, and where the database itself enforces the rules. The code and database files are on GitHub, and the link is in our report. Thanks for watching."),
]),
]
css="body{font:15px/1.5 Arial,sans-serif;max-width:1100px;margin:24px auto;padding:0 16px;color:#222}h1{font-size:22px}h2{background:#8c1d40;color:#fff;padding:8px 12px;margin:28px 0 0;font-size:17px}table{width:100%;border-collapse:collapse}td,th{border:1px solid #ccc;padding:10px;vertical-align:top}th{background:#f3f3f3;text-align:left}td.do{width:38%;background:#fff8e1}td.say{width:62%}.n{color:#888;font-size:12px}.tip{background:#eef;padding:10px;margin:12px 0}@media print{h2{break-after:avoid}tr{break-inside:avoid}}"
out=["<!DOCTYPE html><meta charset=utf-8><title>Group 36 demo, side by side</title><style>"+css+"</style><h1>Group 36 demo: what to DO next to what to SAY</h1>",
"<div class=tip><b>Start state:</b> python setup_db.py, python app.py, Chrome at 110% on the login page, pgAdmin on tax_organizer with Tab A (table list, tax_year rules) and Tab B (latest income row), ER diagram open. Maya starts at income $73,738.42, expenses $629.99, tax paid $9,450.00, 3 pending documents. Min amount goes in the <b>Min amount</b> box, not Keyword.</div>"]
for t,rows in P:
    out.append(f"<h2>{html.escape(t)}</h2><table><tr><th>DO (screen / click)</th><th>SAY</th></tr>")
    for i,(d,s) in enumerate(rows,1):
        out.append(f"<tr><td class=do><span class=n>{i}</span><br>{html.escape(d)}</td><td class=say>{s}</td></tr>")
    out.append("</table>")
open("DEMO_SIDE_BY_SIDE.html","w",encoding="utf-8").write("\n".join(out))
