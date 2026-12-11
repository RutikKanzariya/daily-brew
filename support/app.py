"""Support tool web page. Run:  python support/app.py   then open http://127.0.0.1:8000"""
import argparse
from datetime import datetime
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

import core

STYLE = """
body{font:15px/1.5 system-ui,sans-serif;max-width:960px;margin:0 auto;padding:16px;color:#222;background:#faf8f5}
nav a{margin-right:16px;color:#6b3e1d;font-weight:600}
.card{background:#fff;border:1px solid #e4ddd3;border-radius:8px;padding:14px;margin:14px 0}
textarea{width:100%;box-sizing:border-box;min-height:200px;font:inherit;padding:8px}
input[type=search]{font:inherit;padding:8px;width:min(320px,70%)}
button{font:inherit;padding:8px 14px;background:#6b3e1d;color:#fff;border:0;border-radius:6px;cursor:pointer}
.wrap{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{border-bottom:1px solid #eee;padding:6px 8px;text-align:left;white-space:nowrap}
tr.stuck{background:#fde8e4}
.flag{background:#b3261e;color:#fff;border-radius:4px;padding:1px 6px;font-size:12px;margin-left:6px}
"""


def page(title, body):
    return (f"<!doctype html><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
            f"<title>{escape(title)}</title><style>{STYLE}</style>"
            "<nav><a href='/'>Open tickets</a><a href='/flags'>Flags</a></nav>"
            "<form action='/search'><p><input type=search name=q placeholder='Phone, order ID or AWB'> "
            f"<button>Search</button></p></form><h1>{escape(title)}</h1>{body}")


def orders_table(orders, now):
    if not orders:
        return "<p>No orders found.</p>"
    rows = ""
    for o in orders:
        stuck = core.is_stuck(o, now)
        flag = ""
        if stuck:
            basis = "since shipped" if o["shipped_at"] else "since ordered"
            flag = f"<span class=flag>stuck {core.days_in_transit(o, now):.0f} days {basis}</span>"
        cells = [o["created_at"][:10], o["customer_name"], o["customer_phone"], o["items"],
                 f"₹{o['total']}", o["courier"] or "-", o["awb"] or "-", o["pincode"]]
        rows += (f"<tr{' class=stuck' if stuck else ''}><td>{escape(o['order_id'])}</td>"
                 f"<td>{escape(o['status'])}{flag}</td>"
                 + "".join(f"<td>{escape(str(c))}</td>" for c in cells) + "</tr>")
    head = "".join(f"<th>{h}</th>" for h in
                   ["Order", "Status", "Date", "Name", "Phone", "Items", "Total", "Courier", "AWB", "Pincode"])
    return f"<div class=wrap><table><tr>{head}</tr>{rows}</table></div>"


def tickets_page(db, now):
    repeat = {r["customer_phone"]: r["open_tickets"] for r in core.repeat_ticket_customers(db)}
    body = ""
    for t in core.open_tickets(db):
        orders = core.orders_for(db, t["customer_phone"])
        flag = (f"<span class=flag>{repeat[t['customer_phone']]} open tickets</span>"
                if t["customer_phone"] in repeat else "")
        older_stuck = [o["order_id"] for o in orders[1:] if core.is_stuck(o, now)]
        warning = (f"<p class=flag>Also check older stuck order: {escape(', '.join(older_stuck))}</p>"
                   if older_stuck else "")
        body += (f"<div class=card><b>{escape(t['ticket_id'])}</b> · {escape(t['channel'])} · "
                 f"{escape(t['created_at'][:16].replace('T', ' '))} · "
                 f"<a href='/search?q={escape(t['customer_phone'])}'>{escape(t['customer_phone'])}</a>{flag}"
                 f"<p>“{escape(t['message'])}”</p>{warning}"
                 f"<p><b>Latest order</b></p>{orders_table(orders[:1], now)}"
                 f"<form method=post action='/reply'><input type=hidden name=ticket_id value='{escape(t['ticket_id'])}'>"
                 f"<p><b>Suggested reply</b> (edit before saving)</p>"
                 f"<textarea name=reply required>{escape(core.suggest_reply(orders, now))}</textarea>"
                 f"<button>Save reply and close from queue</button></form></div>")
    return page("Open tickets", body or "<p>No open tickets.</p>")


def flags_page(db, now):
    repeat = "".join(
        f"<li><a href='/search?q={escape(r['customer_phone'])}'>{escape(r['customer_phone'])}</a>: "
        f"{r['open_tickets']} open tickets</li>" for r in core.repeat_ticket_customers(db))
    stuck = core.stuck_orders(db, now)
    return page("Flags", f"<h2>Customers with more than 1 open ticket</h2><ul>{repeat or '<li>None</li>'}</ul>"
                f"<h2>Shipped more than {core.STUCK_AFTER_DAYS} days ago, not delivered ({len(stuck)})</h2>"
                f"{orders_table(stuck, now)}")


def make_handler(db, clock):
    class Handler(BaseHTTPRequestHandler):
        def send_page(self, html, code=200):
            data = html.encode()
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            url = urlparse(self.path)
            if url.path == "/":
                self.send_page(tickets_page(db, clock()))
            elif url.path == "/flags":
                self.send_page(flags_page(db, clock()))
            elif url.path == "/search":
                query = parse_qs(url.query).get("q", [""])[0]
                self.send_page(page(f"Search: {query}", orders_table(core.search(db, query), clock())))
            else:
                self.send_page(page("Not found", ""), 404)

        def do_POST(self):
            # Refuse form posts coming from other websites open in the same browser.
            origin = self.headers.get("Origin")
            if origin and urlparse(origin).netloc != self.headers.get("Host"):
                return self.send_page(page("Forbidden", ""), 403)
            if self.path != "/reply":
                return self.send_page(page("Not found", ""), 404)
            length = int(self.headers.get("Content-Length", 0))
            form = parse_qs(self.rfile.read(length).decode())
            ticket_id = form.get("ticket_id", [""])[0]
            reply = form.get("reply", [""])[0].strip()
            if not reply or not core.save_reply(db, ticket_id, reply):
                return self.send_page(page("Not saved", "<p>Empty reply, or ticket already handled.</p>"), 400)
            self.send_response(303)
            self.send_header("Location", "/")
            self.end_headers()

    return Handler


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--today", help="pretend today is this date, e.g. 2026-12-10")
    parser.add_argument("--rebuild", action="store_true", help="re-import the CSV files")
    args = parser.parse_args()
    db_path = core.HERE / "support.db"
    if args.rebuild:
        db_path.unlink(missing_ok=True)
    fixed = datetime.fromisoformat(args.today).replace(hour=12) if args.today else None
    server = HTTPServer(("127.0.0.1", args.port), make_handler(core.connect(db_path), lambda: fixed or datetime.now()))
    print(f"Support tool on http://127.0.0.1:{args.port}  (Ctrl+C to stop)")
    server.serve_forever()
