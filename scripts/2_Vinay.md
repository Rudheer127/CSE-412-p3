# Group 36 demo: Vinay's part

Read the spoken lines out loud twice. Change any word that feels stiff, but keep the steps and numbers. Say your own name at the start and name the next speaker at the end. Fresh data first: `python setup_db.py`. Maya's 2026 year starts at income $73,738.42, expenses $629.99, tax paid $9,450.00, 3 documents pending.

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
