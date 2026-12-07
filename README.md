# Tax Record Organizer (CSE 412 Phase 03)
Flask + PostgreSQL web app to keep income, expenses, tax payments and tax documents together per tax year. Made-up data only.

## Setup
1. Install Python 3.10+ and PostgreSQL 14+.
2. `pip install -r requirements.txt`
3. Set DB credentials (PowerShell; defaults: localhost:5432, db `tax_organizer`, user `postgres`, empty password):
   ```
   $env:DB_USER="postgres"; $env:DB_PASSWORD="<your password>"
   # optional: DB_HOST, DB_PORT, DB_NAME
   ```
4. (Resets all data, safe to re-run.) Create schema + sample data + demo passwords: `python setup_db.py`
   (or restore `database/tax_organizer_dump.sql` with `psql -d tax_organizer -f database/tax_organizer_dump.sql`; the dump has the demo password hashes).
5. Run: `python app.py` then open http://127.0.0.1:5000

## Demo login
`maya.patel@example.com` / `Tax2026!` (also jordan.reyes, priya.raman, marcus.bell, elena.novak, sam.okafor @example.com, same password).

## Files
- `app.py` routes + SQL, `db.py` connection, `setup_db.py` DB loader
- `database/schema.sql`, `seed.sql`, `tax_organizer_dump.sql`
- `templates/`, `static/style.css`
