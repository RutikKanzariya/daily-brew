"""BM25 keyword search over the knowledge base. No dependencies."""
import glob
import math
import re
from collections import Counter

STOPWORDS = set("""a an and are at be can do does for from have how i in is it its me my of on or
our so that the there this to we what when where who will with you your any after
daily brew hai ka ki ke ko se""".split())

# Customer wording -> words used in the KB. Covers common Hinglish and synonyms.
SYNONYMS = {
    "kitne": "", "din": "days", "chalega": "opened finish keep", "kharab": "refrigerated opened",
    "kaise": "", "banaye": "mix steep", "banau": "mix steep", "banate": "mix steep",
    "paise": "refund", "wapas": "refund", "kab": "delivery", "milega": "delivery",
    "discount": "off code", "offer": "off code", "coupon": "code", "deal": "off code",
    "cost": "price", "rate": "price", "cod": "cash delivery", "pay": "accepts upi cards",
    "last": "finish keep", "fresh": "finish keep", "expire": "best-before keep",
    "leaked": "leaking", "broken": "damaged", "money": "refund",
}


def load_entries(pattern="kb/*.yaml"):
    # pattern="kb/*.yaml" read file and eaxh entry id, topic and text.
    entries = []
    for path in sorted(glob.glob(pattern)):
        # glob is used for the find and search for pattern.
        with open(path, encoding="utf-8") as f:
            blocks = re.split(r"^- id:", f.read(), flags=re.M)[1:]

#             - id: kb-001
#               topic: storage
#               text: Keep Daily Brew...
#               " kb-001\n  topic: storage\n  text: Keep Daily...\n",

        for block in blocks:
            match = re.match(r"\s*(\S+)\s+topic:\s*(\S+)\s+text:\s*(.+)", block, re.S)
            if not match:
                raise ValueError(f"Bad KB entry in {path}: {block[:60]!r}")
            kb_id, topic, text = match.groups()
            entries.append({"id": kb_id, "topic": topic, "text": " ".join(text.split())})
    return entries


def tokenize(text):
    words = []
    for word in re.findall(r"[a-z0-9]+(?:-[a-z]+)?", text.lower()):
        if word in STOPWORDS:
            continue
        if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
            word = word[:-1]  # crude plural stripping: bottles -> bottle
        words.append(word)
    return words


def expand(question):
    # those words that are releated to to each other.
    extra = [SYNONYMS[w] for w in re.findall(r"[a-z]+", question.lower()) if w in SYNONYMS]
    return " ".join([question] + extra)


def search(question, entries, top_k=3, k1=1.5, b=0.75):
    # Assign score to each entry.
    """Return up to top_k (score, entry) pairs with score > 0, best first."""
    docs = [Counter(tokenize(f"{e['topic']} {e['text']}")) for e in entries]
    avg_len = sum(sum(d.values()) for d in docs) / len(docs)
    scored = []
    for entry, doc in zip(entries, docs):
        score = 0.0
        for term in set(tokenize(expand(question))):
            tf = doc[term]
            if not tf:
                continue
            df = sum(1 for d in docs if term in d)
            idf = math.log(1 + (len(docs) - df + 0.5) / (df + 0.5))
            score += idf * tf * (k1 + 1) / (tf + k1 * (1 - b + b * sum(doc.values()) / avg_len))
        if score > 0:
            scored.append((score, entry))
    scored.sort(key=lambda pair: -pair[0])
    return scored[:top_k]
