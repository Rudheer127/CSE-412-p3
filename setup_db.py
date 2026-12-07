"""Create the database (if missing), load schema + seed, set demo passwords.
Usage: python setup_db.py   (reads DB_* env vars, see db.py)"""
import os

import psycopg2
from werkzeug.security import generate_password_hash

from db import DEMO_PASSWORD, cfg, connect

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database")


def main():
    admin = psycopg2.connect(**{**cfg(), "dbname": "postgres"})
    admin.autocommit = True
    with admin.cursor() as c:
        c.execute("SELECT 1 FROM pg_database WHERE datname=%s", (cfg()["dbname"],))
        if not c.fetchone():
            c.execute(f'CREATE DATABASE "{cfg()["dbname"]}"')
    admin.close()
    conn = connect()
    with conn, conn.cursor() as cur:
        for f in ("schema.sql", "seed.sql"):
            cur.execute(open(os.path.join(HERE, f), encoding="utf-8").read())
        cur.execute("UPDATE app_user SET password_hash=%s", (generate_password_hash(DEMO_PASSWORD),))
        cur.execute("SELECT (SELECT count(*) FROM app_user) AS c0,(SELECT count(*) FROM tax_year) AS c1,"
                    "(SELECT count(*) FROM income_record) AS c2,(SELECT count(*) FROM expense_record) AS c3,"
                    "(SELECT count(*) FROM tax_payment) AS c4,(SELECT count(*) FROM tax_document) AS c5")
        print("users, years, income, expense, payments, documents =", tuple(cur.fetchone().values()))
    print("Done. Demo login: maya.patel@example.com /", DEMO_PASSWORD)


if __name__ == "__main__":
    main()
