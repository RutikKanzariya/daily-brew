"""Data and rules for the support tool. No web code here."""
import csv
import re
import sqlite3
from datetime import datetime
from pathlib import Path

# '''
# Perform main SIX Tasks
# 1.connects to the SQLite DB and import CSV Data
# 2. Identifies wheather a customer entered an order ID Phone.
# 3. Find the customers order.
# 4. Checked wheather an order is delayed.
# 5. Generates the suggested customer-support reply.
# 6. Savs an edited reply in the DB withput actually sending it.


# '''

HERE = Path(__file__).parent
STUCK_AFTER_DAYS = 7

SCHEMA = """
CREATE TABLE orders (
    order_id TEXT PRIMARY KEY, 
    customer_phone TEXT NOT NULL, 
    customer_name TEXT,
    created_at TEXT NOT NULL, 
    status TEXT NOT NULL, 
    courier TEXT, 
    awb TEXT,
    pincode TEXT, 
    items TEXT, 
    total INTEGER, 
    shipped_at TEXT
    );
CREATE INDEX idx_orders_phone ON orders (customer_phone, created_at DESC);
CREATE INDEX idx_orders_awb ON orders (awb);
CREATE INDEX idx_orders_status ON orders (status);


CREATE TABLE tickets (
    ticket_id TEXT PRIMARY KEY, 
    customer_phone TEXT NOT NULL, 
    created_at TEXT,
    channel TEXT, 
    message TEXT, 
    status TEXT, 
    reply TEXT
    );
CREATE INDEX idx_tickets_phone ON tickets (customer_phone, status);
"""
# Index helps us SQLite find matching records faster.
def connect(db_path, data_dir=HERE):
    """Open the database, importing the CSVs the first time."""
    # Checkwheather the DB is NEW.
    fresh = str(db_path) == ":memory:" or not Path(db_path).exists()
    # Connects to the DB.
    db = sqlite3.connect(db_path)
    # set row factory.
    db.row_factory = sqlite3.Row # sqlite return tuple. and using that we can accessdb['order_id']
    if fresh:
        db.executescript(SCHEMA)
        for table, columns in (("orders", 11), ("tickets", 6)):
            with open(Path(data_dir) / f"{table}.csv", newline="", encoding="utf-8") as f:
                rows = list(csv.reader(f))[1:]
            # Get DB Columns Name
            names = ",".join(c["name"] for c in db.execute(f"PRAGMA table_info({table})"))

            names = ",".join(names.split(",")[:columns])
            
            # Insert CSV Data into the DB.
            db.executemany(f"INSERT INTO {table} ({names}) VALUES ({','.join('?' * columns)})", rows)
            # executemany --> execute the same SQL Stmt for multiple rows.
        db.commit()
    return db

# Identifying the customer input.
def normalise_query(query):
    """Return (kind, value): kind is 'order', 'phone' or 'awb'."""
    q = re.sub(r"[\s\-()]", "", query).upper()
    if re.fullmatch(r"DB\d+", q):
        return "order", q
    phone = re.fullmatch(r"(?:\+?91|0)?(\d{10})", q)
    if phone:
        return "phone", phone.group(1)
    return "awb", q

# Searching customer orders.
def search(db, query):
    """All orders of the matching customer, newest first."""
    kind, value = normalise_query(query)
    if not value:
        return []
    if kind == "phone":
        phone = value
    else:
        column = {"order": "order_id", "awb": "awb"}[kind]
        row = db.execute(f"SELECT customer_phone FROM orders WHERE {column} = ?", (value,)).fetchone()
        if not row:
            return []
        phone = row["customer_phone"]
    return orders_for(db, phone)


def orders_for(db, phone):
    return db.execute("SELECT * FROM orders WHERE customer_phone = ? ORDER BY created_at DESC",
                      (phone,)).fetchall()

# Fun calc how many days have passed since the order was shipped.
def days_in_transit(order, now):
    """Days since shipping. Falls back to the order date when shipped_at is unknown."""
    since = datetime.fromisoformat(order["shipped_at"] or order["created_at"])
    return (now - since).total_seconds() / 86400

# Checking dealy orders.
# order must be shipped and shipping duration must be grater than 7 days.
def is_stuck(order, now):
    return order["status"] == "shipped" and days_in_transit(order, now) > STUCK_AFTER_DAYS

# Find all delayed orders.
def stuck_orders(db, now):
    rows = db.execute("SELECT * FROM orders WHERE status = 'shipped'").fetchall()
    return sorted((r for r in rows if is_stuck(r, now)), key=lambda r: -days_in_transit(r, now))

# finding repeat complaints -- customer who have more than one open support tickets.
def repeat_ticket_customers(db):
    return db.execute("""SELECT customer_phone, COUNT(*) AS open_tickets FROM tickets
                         WHERE status = 'open' GROUP BY customer_phone
                         HAVING COUNT(*) > 1 ORDER BY open_tickets DESC""").fetchall()

# Getting open support tickets.
def open_tickets(db):
    return db.execute("SELECT * FROM tickets WHERE status = 'open' ORDER BY created_at").fetchall()

# Generating the customer support reply
def suggest_reply(orders, now):
    """A draft based on the latest order's status. A person edits it before sending."""
    # Check wheather the order is exists.
    if not orders:
        return ("Hi, sorry for the trouble. I couldn't find an order for this phone number. "
                "Could you share your order number (it starts with DB)?")
    # Get teh latest order.
    order = orders[0]
    # Get customer details.
    name = order["customer_name"].split()[0]
    oid, courier, awb = order["order_id"], order["courier"], order["awb"]
    # Generate reply based on order status.
    if order["status"] == "packed":
        body = (f"your order {oid} is packed and waiting to be shipped. "
                "We'll share the tracking number once the courier picks it up.")
    elif order["status"] == "shipped":
        if is_stuck(order, now):
            body = (f"your order {oid} is taking longer than it should, and we're sorry. "
                    f"We are following up with {courier} (tracking number {awb}) and will update you.")
        else:
            body = (f"your order {oid} is on the way with {courier} (tracking number {awb}). "
                    "Delivery usually takes 3-7 business days.")
    elif order["status"] == "delivered":
        body = (f"our records show order {oid} as delivered by {courier} (tracking number {awb}). "
                "If you haven't received it, please reply and we'll raise it with the courier.")
    elif order["status"] == "returned":
        body = (f"order {oid} was returned to us, and we're sorry about that. "
                "Would you like us to send it again, or should we check a refund for you?")
    else:
        body = f"we're checking on your order {oid} and will update you."

        # Cjeck the prev orders.
    others = [o for o in orders[1:] if o["status"] == "shipped"]
    if others:
        o = others[0]
        body += (f"\n\nYour earlier order {o['order_id']} is also still in transit with "
                 f"{o['courier']} (tracking number {o['awb']})")
        body += ", and we are following up on the delay." if is_stuck(o, now) else "."
        # Return the finalreply.
    return f"Hi {name}, {body}\n\n- Team Daily Brew"

# save the edited reply into the DB.
def save_reply(db, ticket_id, reply):
    """Record the edited reply. Nothing is actually sent to the customer."""
    cursor = db.execute("UPDATE tickets SET reply = ?, status = 'replied' "
                        "WHERE ticket_id = ? AND status = 'open'", (reply, ticket_id))
    db.commit()
    return cursor.rowcount == 1
