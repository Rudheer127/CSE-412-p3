# Group 36 demo: Ganesh's part

Read the spoken lines out loud twice. Change any word that feels stiff, but keep the steps and numbers. Say your own name at the start and name the next speaker at the end. Fresh data first: `python setup_db.py`. Maya's 2026 year starts at income $73,738.42, expenses $629.99, tax paid $9,450.00, 3 documents pending.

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
