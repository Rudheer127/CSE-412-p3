-- Run these in pgAdmin during the demo (one at a time).

-- Part 1: schema
-- \dt
-- \d tax_year

-- Part 3: the row Lalith just inserted (newest income record)
SELECT income_id, tax_year_id, income_source, amount, record_date, note
FROM income_record
ORDER BY income_id DESC
LIMIT 1;

-- Optional, after the update: same row with the edited note
-- SELECT income_id, note FROM income_record ORDER BY income_id DESC LIMIT 1;

-- Optional, Part 4: show cascade (count rows for a year before and after deleting it)
-- SELECT tax_year_id, tax_year FROM tax_year WHERE user_id = 1 ORDER BY tax_year;
