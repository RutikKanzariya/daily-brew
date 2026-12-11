import unittest

import brew_buddy as bb
import retrieval

ENTRIES = retrieval.load_entries()


class OrderShortcut(unittest.TestCase):
    def test_status_questions_skip_llm(self):
        for q in ["My order hasn't arrived.", "My order hasn\u2019t arrived.", "Where is my parcel?",
                  "order DB10231 status?", "when will my order arrive?", "I never got my coffee",
                  "mera order abhi tak nahi aaya, kab milega?"]:
            self.assertTrue(bb.is_order_status(q), q)

    def test_other_questions_are_not_swallowed(self):
        for q in ["Where is my coffee sourced from?", "How long will delivery take to my pin code?",
                  "Is my order eligible for free shipping if it is still under 499?",
                  "My order arrived damaged", "I want to cancel my order, it still hasn't shipped"]:
            self.assertFalse(bb.is_order_status(q), q)


class Planning(unittest.TestCase):
    def test_medical_always_gets_safety_rule_and_big_model(self):
        for q in ["Is it okay to drink coffee during pregnancy?", "Can kids drink this?",
                  "I have a heart condition, where is my order?"]:
            route, model, found = bb.plan(q, ENTRIES)
            self.assertEqual((route, model), ("medical", bb.llm.BIG_MODEL), q)
            self.assertIn("kb-003", [e["id"] for e in found], q)

    def test_retrieval_finds_the_right_entry(self):
        cases = {"How do I make cold brew at home?": "kb-002", "cold brew kitne din chalega?": "kb-001",
                 "Is there any discount running right now?": "kb-013",
                 "Do you offer cash on delivery?": "kb-017",
                 "How much caffeine is in one bottle of cold brew?": "kb-005"}
        for q, kb_id in cases.items():
            self.assertIn(kb_id, [e["id"] for e in bb.plan(q, ENTRIES)[2]], q)


if __name__ == "__main__":
    unittest.main()
