# Group 36 demo: Rudheer's part

Read the spoken lines out loud twice. Change any word that feels stiff, but keep the steps and numbers. Say your own name at the start and name the next speaker at the end. Fresh data first: `python setup_db.py`. Maya's 2026 year starts at income $73,738.42, expenses $629.99, tax paid $9,450.00, 3 documents pending.

## Part 1: Rudheer (0:00 to 2:10) Intro and the database

**Screen:** ER diagram window, then pgAdmin.

**Say:**

Hi everyone, we're Group 36, and this is our Phase 3 demo for CSE 412. I'm Rudheer, and with me are Vinay, Lalith and Ganesh.

Our project is a Tax Record Organizer. Think about tax season. Your W-2 is in one folder, a receipt is buried in your email, and you can't remember when you made your last estimated payment. Our app puts all of that in one place, sorted by tax year. It doesn't calculate taxes or file anything. You just keep your records straight, and once you've filed, you save the refund or the amount you owe.

Let me show the database first. This is the ER diagram from Phase 1. A user has many tax years, and each tax year has income records, expense records, tax payments and tax documents.

**Screen:** switch to pgAdmin. Run `\dt` (or expand Tables), then `\d tax_year`.

Here it is in PostgreSQL, six tables. If I open tax_year, you can see the rules we put in the database itself. Every user gets one row per year, so you can't add 2026 twice. A refund or an amount owed can only be saved once the year is marked as filed. And every foreign key cascades on delete, so if a year is removed, everything under it goes with it. Money is stored as NUMERIC with two decimals, so we never get rounding errors.

The app on top is Flask with psycopg2, and every query is parameterized. Vinay is going to walk you through it.
