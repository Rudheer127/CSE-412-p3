# Group 36 demo: Lalith's part

Read the spoken lines out loud twice. Change any word that feels stiff, but keep the steps and numbers. Say your own name at the start and name the next speaker at the end. Fresh data first: `python setup_db.py`. Maya's 2026 year starts at income $73,738.42, expenses $629.99, tax paid $9,450.00, 3 documents pending.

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
