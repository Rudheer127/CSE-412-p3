"""Tax Record Organizer - Flask + PostgreSQL (CSE 412 Phase 03)."""
import os
from datetime import date
from functools import wraps

import psycopg2
from flask import (Flask, abort, flash, g, redirect, render_template, request,
                   session, url_for)
from werkzeug.security import check_password_hash, generate_password_hash

from db import connect

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-secret")

PAYMENT_TYPES = ["withholding", "estimated", "extension", "balance_due"]
DOC_TYPES = ["W-2", "1099-NEC", "1099-INT", "1099-DIV", "1099-K", "1098", "1098-T",
             "1098-E", "receipt", "other"]
STATUSES = ["in_progress", "ready_to_file", "filed"]

# One config drives add / edit / delete / list for all four record tables.
# field = (column, label, input type, options, required)
KINDS = {
    "income": dict(table="income_record", pk="income_id", title="Income", sort="record_date",
                   fields=[("income_source", "Source", "text", None, True),
                           ("amount", "Amount ($)", "number", None, True),
                           ("record_date", "Date", "date", None, True),
                           ("note", "Note", "text", None, False)]),
    "expense": dict(table="expense_record", pk="expense_id", title="Expenses", sort="record_date",
                    fields=[("category", "Category", "text", None, True),
                            ("amount", "Amount ($)", "number", None, True),
                            ("record_date", "Date", "date", None, True),
                            ("note", "Note", "text", None, False)]),
    "payment": dict(table="tax_payment", pk="payment_id", title="Tax payments", sort="payment_date",
                    fields=[("payment_type", "Type", "select", PAYMENT_TYPES, True),
                            ("amount", "Amount ($)", "number", None, True),
                            ("payment_date", "Date", "date", None, True)]),
    "document": dict(table="tax_document", pk="document_id", title="Documents", sort="document_name",
                     fields=[("document_type", "Type", "select", DOC_TYPES, True),
                             ("document_name", "Name", "text", None, True),
                             ("received_status", "Status", "select", ["pending", "received"], True),
                             ("date_received", "Date received", "date", None, False)]),
}
TEXT_COLS = {"income_source", "note", "category", "document_name", "payment_type", "document_type"}


# ---------- helpers ----------
def db():
    if "conn" not in g:
        g.conn = connect()
    return g.conn


@app.teardown_appcontext
def close_db(_):
    conn = g.pop("conn", None)
    if conn:
        conn.close()


def q(sql, args=(), one=False):
    with db().cursor() as cur:
        cur.execute(sql, args)
        rows = cur.fetchall()
    db().commit()
    return (rows[0] if rows else None) if one else rows


def run(sql, args=()):
    """Write statement; flash the DB's own message if a constraint rejects it."""
    try:
        with db().cursor() as cur:
            cur.execute(sql, args)
            rows = cur.fetchall() if cur.description else []
        db().commit()
        return True, rows
    except psycopg2.Error as e:
        db().rollback()
        c = e.diag.constraint_name
        flash(f"Database rejected this change{f' ({c})' if c else ''}: {e.diag.message_primary}", "error")
        return False, []


def login_required(f):
    @wraps(f)
    def w(*a, **k):
        if "uid" not in session:
            return redirect(url_for("login"))
        return f(*a, **k)
    return w


def own_year(year_id):
    row = q("SELECT * FROM tax_year WHERE tax_year_id=%s AND user_id=%s", (year_id, session["uid"]), one=True)
    if not row:
        abort(404)
    return row


def form_values(kind):
    """Read + normalize the form: blank optional -> NULL, doc date follows status."""
    vals = {}
    for col, _, _, _, req in KINDS[kind]["fields"]:
        v = request.form.get(col, "").replace("\x00", "").strip()
        vals[col] = v or None
    if kind == "document":
        if vals["received_status"] == "pending":
            vals["date_received"] = None
        elif not vals["date_received"]:
            vals["date_received"] = date.today().isoformat()
    return vals


def money(v):
    return f"${v:,.2f}" if v is not None else "-"


app.jinja_env.filters["money"] = money
app.jinja_env.filters["label"] = lambda s: str(s).replace("_", " ").title()


@app.context_processor
def inject():
    return dict(KINDS=KINDS, session=session)


# ---------- auth ----------
@app.route("/")
def index():
    return redirect(url_for("dashboard" if "uid" in session else "login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = q("SELECT * FROM app_user WHERE email=%s", (request.form["email"].strip().lower(),), one=True)
        if u and check_password_hash(u["password_hash"], request.form["password"]):
            session.clear()
            session.update(uid=u["user_id"], name=u["full_name"])
            return redirect(url_for("dashboard"))
        flash("Wrong email or password.", "error")
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        pw = request.form["password"]
        if not request.form["full_name"].strip():
            flash("Name is required.", "error")
        elif len(pw) < 6:
            flash("Password must be at least 6 characters.", "error")
        else:
            ok, rows = run("INSERT INTO app_user (full_name, email, password_hash) VALUES (%s,%s,%s) "
                           "RETURNING user_id, full_name",
                           (request.form["full_name"].strip(), request.form["email"].strip().lower(),
                            generate_password_hash(pw)))
            if ok:
                session.update(uid=rows[0]["user_id"], name=rows[0]["full_name"])
                return redirect(url_for("dashboard"))
    return render_template("register.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# ---------- dashboard / tax years ----------
@app.route("/dashboard")
@login_required
def dashboard():
    # Each total is summed in its own subquery so the joins do not multiply rows.
    years = q("""
        SELECT ty.tax_year_id, ty.tax_year, ty.record_status, ty.result_type, ty.result_amount,
               COALESCE(i.t,0) AS income, COALESCE(e.t,0) AS expenses,
               COALESCE(p.t,0) AS paid, COALESCE(d.n,0) AS docs_pending
        FROM tax_year ty
        LEFT JOIN (SELECT tax_year_id, SUM(amount) t FROM income_record  GROUP BY 1) i USING (tax_year_id)
        LEFT JOIN (SELECT tax_year_id, SUM(amount) t FROM expense_record GROUP BY 1) e USING (tax_year_id)
        LEFT JOIN (SELECT tax_year_id, SUM(amount) t FROM tax_payment    GROUP BY 1) p USING (tax_year_id)
        LEFT JOIN (SELECT tax_year_id, COUNT(*) n FROM tax_document
                   WHERE received_status='pending' GROUP BY 1) d USING (tax_year_id)
        WHERE ty.user_id=%s ORDER BY ty.tax_year DESC""", (session["uid"],))
    return render_template("dashboard.html", years=years)


@app.route("/year/add", methods=["POST"])
@login_required
def year_add():
    ok, rows = run("INSERT INTO tax_year (user_id, tax_year) VALUES (%s,%s) RETURNING tax_year_id",
                   (session["uid"], request.form["tax_year"]))
    return redirect(url_for("year_view", year_id=rows[0]["tax_year_id"]) if ok else url_for("dashboard"))


@app.route("/year/<int:year_id>")
@login_required
def year_view(year_id):
    year = own_year(year_id)
    kw = request.args.get("q", "").replace("\x00", "").strip()
    tab = request.args.get("tab", "income")
    k = get_kind(tab)
    counts = q("SELECT (SELECT count(*) FROM income_record  WHERE tax_year_id=%(y)s) AS income,"
               "(SELECT count(*) FROM expense_record WHERE tax_year_id=%(y)s) AS expense,"
               "(SELECT count(*) FROM tax_payment    WHERE tax_year_id=%(y)s) AS payment,"
               "(SELECT count(*) FROM tax_document   WHERE tax_year_id=%(y)s) AS document,"
               "(SELECT COALESCE(SUM(amount),0) FROM income_record  WHERE tax_year_id=%(y)s) AS t_income,"
               "(SELECT COALESCE(SUM(amount),0) FROM expense_record WHERE tax_year_id=%(y)s) AS t_expense,"
               "(SELECT COALESCE(SUM(amount),0) FROM tax_payment    WHERE tax_year_id=%(y)s) AS t_paid,"
               "(SELECT count(*) FROM tax_document WHERE tax_year_id=%(y)s AND received_status='pending') AS pending",
               {"y": year_id}, one=True)
    where, args = "tax_year_id=%s", [year_id]
    if kw:
        cols = [c for c, *_ in k["fields"] if c in TEXT_COLS]
        where += " AND (" + " OR ".join(f"{c} ILIKE %s" for c in cols) + ")"
        args += [f"%{kw}%"] * len(cols)
    rows = q(f"SELECT * FROM {k['table']} WHERE {where} ORDER BY {k['sort']} DESC", args)
    return render_template("year.html", year=year, tab=tab, k=k, rows=rows, kw=kw, counts=counts,
                           statuses=STATUSES)


@app.route("/year/<int:year_id>/update", methods=["POST"])
@login_required
def year_update(year_id):
    own_year(year_id)
    status = request.form["record_status"]
    rtype = request.form.get("result_type") or None
    amt = request.form.get("result_amount") or None
    run("UPDATE tax_year SET record_status=%s, result_type=%s, result_amount=%s WHERE tax_year_id=%s",
        (status, rtype, amt, year_id))
    return redirect(url_for("year_view", year_id=year_id))


@app.route("/year/<int:year_id>/delete", methods=["POST"])
@login_required
def year_delete(year_id):
    own_year(year_id)
    run("DELETE FROM tax_year WHERE tax_year_id=%s", (year_id,))  # children cascade
    flash("Tax year and all its records deleted.", "ok")
    return redirect(url_for("dashboard"))


# ---------- record CRUD (income / expense / payment / document) ----------
def get_kind(kind):
    if kind not in KINDS:
        abort(404)
    return KINDS[kind]


def own_record(kind, pk):
    k = get_kind(kind)
    row = q(f"SELECT t.* FROM {k['table']} t JOIN tax_year y USING (tax_year_id) "
            f"WHERE t.{k['pk']}=%s AND y.user_id=%s", (pk, session["uid"]), one=True)
    if not row:
        abort(404)
    return row


@app.route("/year/<int:year_id>/<kind>/add", methods=["POST"])
@login_required
def record_add(year_id, kind):
    own_year(year_id)
    k, v = get_kind(kind), form_values(kind)
    cols = ["tax_year_id"] + list(v)
    ok, _ = run(f"INSERT INTO {k['table']} ({','.join(cols)}) VALUES ({','.join(['%s'] * len(cols))})",
                [year_id] + list(v.values()))
    if ok:
        flash(f"{k['title']} record added.", "ok")
    return redirect(url_for("year_view", year_id=year_id, tab=kind))


@app.route("/<kind>/<int:pk>/edit", methods=["GET", "POST"])
@login_required
def record_edit(kind, pk):
    k, rec = get_kind(kind), own_record(kind, pk)
    if request.method == "POST":
        v = form_values(kind)
        ok, _ = run(f"UPDATE {k['table']} SET {','.join(c + '=%s' for c in v)} WHERE {k['pk']}=%s",
                    list(v.values()) + [pk])
        if ok:
            flash("Record updated.", "ok")
            return redirect(url_for("year_view", year_id=rec["tax_year_id"], tab=kind))
    return render_template("edit.html", kind=kind, k=k, rec=rec)


@app.route("/<kind>/<int:pk>/delete", methods=["POST"])
@login_required
def record_delete(kind, pk):
    k, rec = get_kind(kind), own_record(kind, pk)
    run(f"DELETE FROM {k['table']} WHERE {k['pk']}=%s", (pk,))
    flash("Record deleted.", "ok")
    return redirect(url_for("year_view", year_id=rec["tax_year_id"], tab=kind))


# ---------- cross-year search ----------
@app.route("/search")
@login_required
def search():
    kind = request.args.get("kind", "income")
    k = get_kind(kind)
    yr = request.args.get("year", type=int)
    if yr is not None and not 2000 <= yr <= 2100:
        yr = None
    kw = request.args.get("q", "").replace("\x00", "").strip()
    lo = request.args.get("min", type=float)
    where, args = ["y.user_id=%s"], [session["uid"]]
    if yr is not None:
        where.append("y.tax_year=%s"); args.append(yr)
    if kw:
        cols = [c for c, *_ in k["fields"] if c in TEXT_COLS]
        where.append("(" + " OR ".join(f"t.{c} ILIKE %s" for c in cols) + ")")
        args += [f"%{kw}%"] * len(cols)
    if lo is not None and any(c == "amount" for c, *_ in k["fields"]):
        where.append("t.amount >= %s"); args.append(lo)
    rows = q(f"SELECT t.*, y.tax_year, y.tax_year_id FROM {k['table']} t JOIN tax_year y USING (tax_year_id) "
             f"WHERE {' AND '.join(where)} ORDER BY y.tax_year DESC, t.{k['sort']} DESC LIMIT 200", args)
    years = q("SELECT tax_year FROM tax_year WHERE user_id=%s ORDER BY 1 DESC", (session["uid"],))
    return render_template("search.html", kind=kind, k=k, rows=rows, years=years,
                           yr=yr or "", kw=kw, lo="" if lo is None else lo, all_kinds=KINDS)


if __name__ == "__main__":
    app.run(debug=False, port=int(os.environ.get("PORT", "5000")))
