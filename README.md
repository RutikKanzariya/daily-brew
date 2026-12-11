# Daily Brew: Brew Buddy (Part B) and "Where is my order?" tool (Part C)

Python 3.10+. No packages to install.

## Run it

**Part B** (needs a free Groq key from console.groq.com)

    cp .env.example .env                 # paste your key into .env
    python baseline.py                   # writes results_baseline.json
    python brew_buddy.py                 # writes results_mine.json
    python report.py --review            # writes eval/review.md for grading
    # mark each answer good/bad in eval/scores.csv
    python report.py                     # prints the results table
    python judge.py                      # optional: LLM grades, compared with yours

Try one question: `python brew_buddy.py "cold brew kitne din chalega?"`

The free tier allows 8,000 tokens a minute, so the scripts may pause and retry. Waiting time is
not counted as latency.

**Part C** (no key needed)

    python support/app.py                # open http://127.0.0.1:8000

Useful flags: `--today 2026-12-10` (repeatable demo), `--rebuild` (reload the CSVs, reopens tickets).

**Tests:** `python -m unittest`

## Part B: what I changed and why

| Change | Why |
|---|---|
| Order-status questions get a fixed reply, no LLM | The KB already says to ask for the order number and hand over, so a model adds cost and a chance to invent a delivery date |
| Top 3 KB entries by BM25 instead of all 18 | Smaller prompt. Keyword search is easy to explain and needs no embedding calls |
| `gpt-oss-20b` for simple questions, `gpt-oss-120b` for medical, upset and Hinglish | The small model is half the price; risky answers stay on the big one |
| `reasoning_effort="low"` | Hidden reasoning tokens are billed as output |
| Prompt asks for under 80 words, same language as customer, and includes today's date | Shorter output; the date is needed to judge whether an offer is still running |
| Prompt forbids offering look-ups, implying stores exist, rewording offer dates, or offering support for off-topic questions | Added after the first real run |
| Prompt forbids saying anything is okay or not okay for health, age or pregnancy | The bot had answered that kids can have it |

Safety: medical questions always get the "consult your doctor" entry (kb-003), even if search misses it.

## Results

| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) | Avg latency (s) | Good answers |
|---|---|---|---|---|---|
| Baseline | 989 | 153 | 22.24 | 1.28 | 12/15 |
| Mine, first prompt | 248 | 52 | 4.25 | 0.75 | 11/15 |
| **Mine, final** | **332** | **48** | **4.92** | **0.51** | **14/15** |

The final version is about 78% cheaper than the baseline, with answers at least about as good.

**What changed after my first real run:** the first prompt was cheaper but gave worse answers than the
baseline. It offered to check pin codes and a "nearest store", offered the support team for IPL news, and
said an offer was valid "from today". Later, trying extra questions, "Can I drink cold brew while
nursing?" was routed as simple, and "Can kids drink this?" was answered with "Kids can have Daily Brew".
I added prompt rules (including one for health and age questions) and the nursing words to the medical
list. The final prompt costs ₹0.67 more per 1,000 than the first one.

**Still wrong in the final run:** the Pune store answer does not offer the support team.

**Baseline's bad answers:** two Hinglish questions answered in Hindi script, and an offer to check a pin
code, which it cannot do.

Grading: suggested by Claude, reviewed by me against `eval/expected.md`.

### LLM as judge (bonus)

`python judge.py` has `gpt-oss-120b` grade all 30 answers against the expected answers and the KB.

| Version | Hand grades | LLM judge | Agreement |
|---|---|---|---|
| Baseline | 12/15 | 15/15 | 12/15 |
| Mine | 14/15 | 15/15 | 14/15 |

All 4 disagreements were the judge passing an answer I had failed, and I kept my grades:

| Answer | Why I failed it |
|---|---|
| Baseline Q7 | Written in Hindi script, though the judge called it Hinglish |
| Baseline Q8 | Written in Hindi script, not Hinglish |
| Baseline Q15 | Offered a "more precise estimate" from a pin code, which the bot cannot do |
| Mine Q9 | Did not offer the support team |

The judge was also inconsistent: it failed baseline Q8 in one run and passed the same answer in the next.
So it is useful for a first pass but cannot replace reading the answers. It is also the same model the
baseline uses, which may bias it.

**Cost formula**, per question: `(input_tokens × input_price + output_tokens × output_price) / 1,000,000 × 92.6`,
then averaged and multiplied by 1,000. Skipped-LLM questions cost 0 and count as 0 tokens in the averages.

| Model | Input $/1M | Output $/1M |
|---|---|---|
| openai/gpt-oss-120b | 0.15 | 0.60 |
| openai/gpt-oss-20b | 0.075 | 0.30 |

Prices from Groq's models page and the exchange rate as of 10 December 2026.

**How to read these numbers**
- 15 questions, one run each. A one-answer difference is not meaningful, and latency varies between runs.
- The routing and synonym rules were written while knowing the test questions, so this score is
  likely higher than on real traffic. The final prompt was also changed after reading the test answers.
- Costs use list price. Groq discounts cached input, which would help the baseline's fixed prompt
  more than mine, so the real gap may be smaller.
- The saving comes from several changes together; I did not measure each one separately.

## Known limits
- Keyword search misses wording it has no synonym for, and Hindi written in Devanagari.
- Routing uses regular expressions, so unusual phrasing can take the wrong route.
- The order-status reply says it is handing over, but no real hand-over is connected.

## Dubai (bonus, design only)
Keep one codebase and move what differs into per-market data: `markets/in/` and `markets/ae/`, each
with a small config (currency, delivery days, today's time zone, support contact, languages) and its
own `offers` and `orders` KB files. Shared facts (brewing, storage, caffeine, safety) live once in
`kb/common/`. The market comes from the customer's phone code or storefront, never guessed from
language. For Arabic, BM25 with an English synonym list will not work, so I would switch retrieval to
multilingual embeddings, have a person review the Arabic fixed replies and safety wording, and add an
Arabic test set before launch.

## Part C

Search by phone (with or without +91), order ID or AWB; open tickets with the latest order and an
editable reply; flags for stuck orders and repeat tickets. "Save reply" records the text in SQLite;
it does not send anything.

Choices I made:
- The sample data has no shipping date, so I added `shipped_at`. Where it is blank, the 7-day rule
  uses the order date and the page says "since ordered".
- The latest order is not always the one the customer means. Asha's latest is *packed* but an older
  one is stuck, so the page warns about it and the draft mentions it.

### Would search still be fast with 1 lakh orders?
Yes. SQLite B-tree indexes find a row in O(log n) steps: the primary key for order ID, an index on
`awb`, and `(customer_phone, created_at)` which also returns orders already sorted. Measured with
`python support/benchmark.py` on 1,00,000 orders (cloud Linux machine, in-memory database):

| Search by | With indexes | Without phone/AWB indexes |
|---|---|---|
| Order ID | 0.016 ms | 4.9 ms |
| Phone | 0.009 ms | 4.9 ms |
| AWB | 0.009 ms | 10.7 ms |

The Flags page is the part that would slow down first: it reads every shipped order. I would filter by
date in SQL with an index on `(status, shipped_at)` and paginate. The server also handles one request
at a time, which is fine for a demo but not for a team.

## With another week
- A larger test set written by someone else, run several times, with each change measured on its own.
- Embedding retrieval compared against BM25.
- A cache for repeated questions.
- Login and an audit trail for the support tool, and a real hand-over from Brew Buddy into tickets.