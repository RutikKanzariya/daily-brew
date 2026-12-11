import sys
import threading
import unittest
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from http.server import HTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "support"))
import app
import core

NOW = datetime(2026, 12, 10, 12, 0)


class SupportRules(unittest.TestCase):
    def setUp(self):
        self.db = core.connect(":memory:")

    def test_row_count(self):
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM orders").fetchone()[0], 1000)

    def test_search_by_phone_order_and_awb_gives_same_orders_newest_first(self):
        for q in ["9876500011", "+91 98765 00011", "db10231", "DL883201"]:
            self.assertEqual([o["order_id"] for o in core.search(self.db, q)], ["DB10233", "DB10231"], q)
        self.assertEqual(core.search(self.db, "DB99999999"), [])
        self.assertEqual(core.search(self.db, ""), [])

    def test_stuck_means_shipped_over_seven_days(self):
        order = {"status": "shipped", "shipped_at": "2026-12-03T12:00:00", "created_at": "2026-12-01T12:00:00"}
        self.assertFalse(core.is_stuck(order, NOW))  # exactly 7 days
        self.assertTrue(core.is_stuck({**order, "shipped_at": "2026-12-03T11:00:00"}, NOW))
        self.assertFalse(core.is_stuck({**order, "status": "delivered"}, datetime(2027, 1, 1)))

    def test_customer_with_two_open_tickets(self):
        self.assertEqual([r["customer_phone"] for r in core.repeat_ticket_customers(self.db)], ["9876500011"])

    def test_reply_mentions_older_stuck_order(self):
        reply = core.suggest_reply(core.orders_for(self.db, "9876500011"), NOW)
        self.assertIn("DB10233 is packed", reply)
        self.assertIn("DB10231 is also still in transit", reply)

    def test_unknown_customer_is_asked_for_order_number(self):
        self.assertIn("order number", core.suggest_reply([], NOW))


class SupportWeb(unittest.TestCase):
    def setUp(self):
        # check_same_thread off: the test server runs in a second thread
        original = core.sqlite3.connect
        core.sqlite3.connect = lambda path: original(path, check_same_thread=False)
        self.db = core.connect(":memory:")
        core.sqlite3.connect = original
        handler = app.make_handler(self.db, lambda: NOW)
        handler.log_message = lambda *args: None
        self.server = HTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.base = f"http://127.0.0.1:{self.server.server_port}"
        self.open = urllib.request.build_opener(urllib.request.ProxyHandler({})).open

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()

    def test_search_input_is_escaped(self):
        html = self.open(f"{self.base}/search?q=%3Cscript%3E").read().decode()
        self.assertNotIn("<script>", html.lower())

    def test_edited_reply_is_saved(self):
        data = urllib.parse.urlencode({"ticket_id": "T501", "reply": "edited text"}).encode()
        self.open(f"{self.base}/reply", data)
        row = self.db.execute("SELECT reply, status FROM tickets WHERE ticket_id='T501'").fetchone()
        self.assertEqual(tuple(row), ("edited text", "replied"))

    def test_post_from_another_site_is_refused(self):
        request = urllib.request.Request(f"{self.base}/reply", b"ticket_id=T501&reply=x",
                                         {"Origin": "http://evil.example"})
        with self.assertRaises(urllib.error.HTTPError) as caught:
            self.open(request)
        self.assertEqual(caught.exception.code, 403)


if __name__ == "__main__":
    unittest.main()
