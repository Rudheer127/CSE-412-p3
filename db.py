"""DB connection from env vars (defaults match a local Postgres)."""
import os

import psycopg2
import psycopg2.extras

DEMO_PASSWORD = "Tax2026!"  # demo accounts only (made-up users)


def cfg():
    return dict(
        host=os.environ.get("DB_HOST", "localhost"),
        port=os.environ.get("DB_PORT", "5432"),
        dbname=os.environ.get("DB_NAME", "tax_organizer"),
        user=os.environ.get("DB_USER", "postgres"),
        password=os.environ.get("DB_PASSWORD", ""),
    )


def connect():
    return psycopg2.connect(cursor_factory=psycopg2.extras.RealDictCursor, **cfg())
