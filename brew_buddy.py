"""Brew Buddy, cheaper version. Builds on baseline.py.

1. Order-status questions get a fixed hand-over reply (no LLM call).
2. Everything else gets only the top 3 KB entries (BM25), not the whole KB.
3. Simple questions go to the small model; sensitive ones to the big model.
"""
import json
import re
import sys
import time
from datetime import date

import llm
import retrieval
from baseline import SYSTEM_PROMPT as BASE_PROMPT

SYSTEM_PROMPT = BASE_PROMPT.replace(
    "Never give medical advice.",
    "Never give medical advice.\n"
    "Reply in the customer's language style (Hinglish if they write Hinglish).\n"
    "Keep it under 80 words. If the customer is upset, apologise first.\n"
    "For health, age or pregnancy questions, never say it is okay or not okay; only say to ask a doctor.\n"
    "You cannot look up, check or estimate anything yourself, so never offer to.\n"
    "Never suggest that a store or service exists unless the knowledge base says so.\n"
    "Give offer dates exactly as written in the knowledge base.\n"
    "If the question is not about Daily Brew or coffee, only say that you can help "
    "with Daily Brew questions; do not offer the support team for it.",
)

MEDICAL = re.compile(
    r"\b(pregnan\w*|breast ?feed\w*|nursing|lactat\w*|heart|bp|blood pressure|diabet\w*|medicine\w*|medication\w*|"
    r"doctor|acidity|ulcer|anxiety|insomnia|kidney|allerg\w*|health\w*|safe for|dawai|"
    r"kids?|child(ren)?|baby|year[- ]old)\b", re.I)
UPSET = re.compile(
    r"\b(worst|ridiculous|angry|pathetic|useless|terrible|horrible|cheat\w*|scam|fraud|"
    r"refund|complain\w*|bakwas|ghatiya)\b|!{2,}", re.I)
HINGLISH = re.compile(
    r"\b(hai|nahi|nahin|kya|kab|kahan|kitne|kitna|mera|meri|chalega|milega|aaya|kaise|chahiye)\b", re.I)

# Order status = the customer's own order AND a "where is it" signal.
OWN_ORDER = re.compile(
    r"\b(my|mera|meri) (\w+ )?(order|parcel|package|delivery|shipment)\b|\bDB\d{5}\b", re.I)
WHERE_IS_IT = re.compile(
    r"\b(where|status|track\w*|delayed|late|kahan|kab|when will)\b", re.I)
NOT_ARRIVED = re.compile(
    r"\b(not|hasn'?t|haven'?t|never|nahi|nahin) (\w+ )?"
    r"(arrived|come|received|got|reached|shipped|delivered|aaya|aayi|mila)\b", re.I)
# "my coffee" counts only with "not arrived", so "where is my coffee sourced from" is not caught.
OWN_COFFEE = re.compile(r"\b(my|mera|meri) (coffee|cold brew)\b", re.I)
# These need a real answer (damage, cancel, refund...), so never short-circuit them.
NOT_STATUS = re.compile(r"\b(damaged?|leak\w*|broken|wrong|cancel\w*|refund|return\w*|money|paise)\b", re.I)

ORDER_REPLY = {
    "en": "Sorry for the wait! Please share your order number (it starts with DB) and "
          "I'll hand this over to our support team to check the status.",
    "hinglish": "Wait karne ke liye sorry! Apna order number (DB se shuru hota hai) bhej dijiye, "
                "main ise status check karne ke liye support team ko de deta hoon.",
}
ORDER_REPLY_WITH_ID = {
    "en": "Sorry for the wait! I'm handing order {id} over to our support team to check the status.",
    "hinglish": "Wait karne ke liye sorry! Order {id} status check karne ke liye support team ko de raha hoon.",
}


def normalise(question):
    return question.replace("’", "'")  # phones type curly apostrophes


def is_order_status(question):
    q = normalise(question)
    if NOT_STATUS.search(q) or MEDICAL.search(q): #Damage, refund, health ke words?
        return False
    missing = NOT_ARRIVED.search(q)
    if OWN_ORDER.search(q) and (missing or WHERE_IS_IT.search(q)):
        return True
    return bool(OWN_COFFEE.search(q) and missing)


def plan(question, entries):
    """Decide what to do, without calling any API. Returns (route, model, kb_entries)."""
    q = normalise(question)
    if is_order_status(q):
        return "order-handover", None, []
    found = [entry for _, entry in retrieval.search(q, entries)]
    by_id = {e["id"]: e for e in entries}
    if MEDICAL.search(q):
        # The safety rule must be in the prompt even if keyword search misses it.
        safety = by_id["kb-003"] 
        found = [safety] + [e for e in found if e is not safety][:2]
        return "medical", llm.BIG_MODEL, found
    if UPSET.search(q):
        return "upset", llm.BIG_MODEL, found
    if HINGLISH.search(q):
        return "hinglish", llm.BIG_MODEL, found
    return "simple", llm.SMALL_MODEL, found


def answer(question, entries=None):
    entries = entries or retrieval.load_entries()
    start, waited = time.time(), llm.waited_s
    route, model, found = plan(question, entries)
    if model is None:
        style = "hinglish" if HINGLISH.search(question) else "en"
        order_id = re.search(r"\bDB\d{5}\b", question, re.I)
        text = (ORDER_REPLY_WITH_ID[style].format(id=order_id.group().upper())
                if order_id else ORDER_REPLY[style])
        tok_in = tok_out = 0
    else:
        kb = "\n".join(f"[{e['id']}] {e['text']}" for e in found) or "(no matching entry)"
        text, tok_in, tok_out = llm.chat(
            SYSTEM_PROMPT.format(kb=kb) + f"\nToday's date: {date.today():%d %B %Y}.", question, model, reasoning_effort="low")
    latency = time.time() - start - (llm.waited_s - waited)
    return {"question": question, "answer": text, "route": route, "model": model,
            "kb_ids": [e["id"] for e in found],
            "input_tokens": tok_in, "output_tokens": tok_out,
            "latency_s": round(latency, 2)}


if __name__ == "__main__":
    kb_entries = retrieval.load_entries()
    if len(sys.argv) > 1:  # try one question: python brew_buddy.py "your question"
        print(json.dumps(answer(" ".join(sys.argv[1:]), kb_entries), indent=2, ensure_ascii=False))
        sys.exit()
    with open("eval/questions.txt", encoding="utf-8") as f:
        questions = [q.strip() for q in f if q.strip()]
    results = [answer(q, kb_entries) for q in questions]
    with open("results_mine.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print("done:", len(results), "questions")