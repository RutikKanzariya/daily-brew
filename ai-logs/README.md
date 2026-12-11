# AI session log: Claude, 10 December 2026

Exported by script from the session's saved record. Includes my messages, Claude's replies, and the commands and file writes Claude ran in its own cloud workspace (not on my computer). Left out: the app's hidden setup text and Claude's internal reasoning. Long inputs and outputs are shortened. Files I attached and my screenshot are not included.


## Me

I have an assignment to complete. I am free to use any AI-powered coding tools, IDEs, frameworks, programming languages, or other development resources. Help me complete it efficiently while ensuring high code quality, clean architecture, proper implementation, and adherence to all the requirements. Guide me through the process step by step and help me deliver a professional, fully functional solution.

## Claude

I can build this with you: Part B first, then A or C. The results table has to come from real model runs with your API key, and you'll need to understand the code for the live round, so I'll keep it simple and explain the choices. Three quick questions first.


**Tool: AskUserQuestion**

~~~~
{
 "questions": [
  {
   "header": "Second part",
   "multiSelect": false,
   "options": [
    {
     "description": "Support tool in Python with SQLite; same language as Part B",
     "label": "Part C (Recommended)"
    },
    {
     "description": "HTML/CSS/JS product page; better if you're stronger in frontend",
     "label": "Part A"
    }
   ],
   "question": "Part B is mandatory. Which second part do you want: A (product page and offer banner) or C (\"Where is my order?\" support tool)?"
  },
  {
   "header": "LLM key",
   "multiSelect": false,
   "options": [
    {
     "label": "Google Gemini"
    },
    {
     "label": "Groq"
    },
    {
     "label": "OpenAI"
    },
    {
     "label": "Claude"
    }
   ],
   "question": "Which LLM API key do you have, or can you get, for running Brew Buddy?"
  },
  {
   "header": "Language",
   "multiSelect": false,
   "options": [
    {
     "description": "The starter code is already Python",
     "label": "Python"
    },
    {
     "description": "Means porting the starter baseline",
     "label": "TypeScript / Node"
    }
   ],
   "question": "Which language are you most comfortable explaining in a live interview?"
  }
 ],
 "title": "Before I build your assignment"
}
~~~~

Result:

~~~~
The user answered: "Part B is mandatory. Which second part do you want: A (product page and offer banner) or C ("Where is my order?" support tool)?"="Part C (Recommended)", "Which LLM API key do you have, or can you get, for running Brew Buddy?"="Groq", "Which language are you most comfortable explaining in a live interview?"="both". Read the answers carefully — they may request clarification, changes, or that you not proceed — and follow what they actually say.
~~~~


## Claude

Python it is, since the starter code is already Python, with Part C and Groq. I'm checking Groq's current models and prices first, because the cost table depends on them.


**Tool: TaskCreate**

~~~~
{
 "description": "Current model IDs, per-million-token prices, free tier limits",
 "subject": "Check Groq models and prices"
}
~~~~


**Tool: TaskCreate**

~~~~
{
 "description": "KB, baseline, eval set, improved version, measurement script",
 "subject": "Build Part B: Brew Buddy"
}
~~~~


**Tool: TaskCreate**

~~~~
{
 "description": "Data generator, SQLite, search, replies, flags, web page",
 "subject": "Build Part C: order support tool"
}
~~~~


**Tool: TaskCreate**

~~~~
{
 "description": "README, CLAUDE.md, AI_NOTES.md, .env.example, ai-logs instructions",
 "subject": "Write docs"
}
~~~~


**Tool: TaskCreate**

~~~~
{
 "description": "Run tests, check pages and scripts, zip and send",
 "subject": "Test and package"
}
~~~~


**Tool: WebSearch**

~~~~
{
 "mode": "extended",
 "query": "Groq pricing per million tokens models 2026"
}
~~~~


**Tool: WebFetch**

~~~~
{
 "prompt": "List all production model IDs with input and output price per million tokens, and rate limits. Note any deprecations.",
 "url": "https://console.groq.com/docs/models"
}
~~~~

Result:

~~~~
Task #1 created successfully: Check Groq models and prices
~~~~

Result:

~~~~
Task #2 created successfully: Build Part B: Brew Buddy
~~~~

Result:

~~~~
Task #3 created successfully: Build Part C: order support tool
~~~~

Result:

~~~~
Task #4 created successfully: Write docs
~~~~

Result:

~~~~
Task #5 created successfully: Test and package
~~~~

Result:

~~~~
<document index="1"><source>Groq Pricing In 2026: Every Model, Tier, And Cost Compared</source><document_content><span index="1-1">Groq · Llama 3.3 70B · $0.59 · $0.79 Groq · GPT-OSS 120B · $0.15 · $0.60 · Groq · Llama 4 Scout · $0.11 · $0.34 · **Groq pricing per million tokens ranges from $0.05 input / $0.08 output (Llama 3.1 8B) to $0.59 input / $0.79 output (Llama 3.3 70B)**.

Groq pricing starts at $0.05 per million input tokens.

# Groq Pricing In 2026: Every Model, Tier, And Cost Compared
Groq pricing follows a pay-as-you-go, tokens-as-a-service model. Input token prices range from $0.05 per million tokens (Llama 3.1 8B) to $0.59 per million tokens (Llama 3.3 70B), with output tokens at $0.08 to $0.79 per million.

# Why Finance Caps What It Can’t See
## Groq Vs. OpenAI Pricing — And How Claude And Gemini Compare
### Flagship / large models
Provider · Model · Input ($ / 1M tokens) · Output ($ / 1M tokens)
Groq · Llama 3.3 70B · $0.59 · $0.79
Groq · GPT-OSS 120B · $0.15 · $0.60

### Mid-tier / efficient models
Provider · Model · Input ($ / 1M tokens) · Output ($ / 1M tokens)
Groq · Llama 4 Scout · $0.11 · $0.34
Groq · Qwen3 32B · $0.29 · $0.59

### Budget / small models
Provider · Model · Input ($ / 1M tokens) · Output ($ / 1M tokens)
Groq · Llama 3.1 8B · $0.05 · $0.08
Groq · GPT-OSS 20B · $0.075 · $0.30
OpenAI · GPT-5.4 Nano · $0.20 · $1.25

## Frequently Asked Questions About Groq Pricing
Groq pricing per million tokens ranges from $0.05 input / $0.08 output (Llama 3.1 8B) to $0.59 input / $0.79 output (Llama 3.3 70B). GPT-OSS 120B sits at $0.15 input / $0.60 output.</span></document_content><metadata key="age">49 days ago</metadata><metadata key="search_provider">anthropic</metadata><metadata key="url">https://www.cloudzero.com/blog/groq-pricing/</metadata></document>

<document index="2"><source>Groq Pricing 2026: GroqCloud API Rates per Model, Batch and Caching Discounts</source><document_content><span index="2-1">Per the GroqCloud models docs (October 2026), **gpt-oss-120b costs $0.15 per million input tokens and $0.60 per million output tokens, gpt-oss-20b costs $0.075 and $0.30**, and the preview model Qwen3.8-27B costs

# Groq Pricing (October 2026): GroqCloud API Rates per Model, Batch Discount, and Rate Limits
Groq API pricing per model from the GroqCloud docs: gpt-oss-120b at $0.15/$0.60 per million tokens, gpt-oss-20b at $0.075/$0.30, Qwen3.8-27B at $0.80/$4.00, Whisper from $0.04 per hour, plus the 50% Batch and prompt-caching discounts

**Groq pricing is per token for chat models and per audio hour for Whisper.** gpt-oss-120b costs $0.15 per million input tokens and $0.60 per million output tokens.

## Groq API Pricing per Model (October 2026)

## Preview, Safety, and Speech Model Pricing

| Qwen3.8-27B (qwen/qwen3.8-27b) | $0.80 in / $4.00 out per 1M tokens | 450 tok/s | 131,072 / 16,384 |

| Llama Prompt Guard 2 22M (meta-llama/llama-prompt-guard-2-22m) | $0.03 in / $0.03 out per 1M tokens | n/a | 512 / 512 |
| Llama Prompt
... [shortened, 14083 more characters]
~~~~

Result:

~~~~
{"error_type": "PERMISSIONS_ERROR", "error_message": "This URL was not in any prior search or fetch result. web_search for it first, then fetch the result link."}
~~~~


**Tool: WebSearch**

~~~~
{
 "allowed_domains": [
  "console.groq.com",
  "groq.com"
 ],
 "mode": "extended",
 "query": "Groq docs supported models deprecations gpt-oss rate limits free plan"
}
~~~~


**Tool: WebSearch**

~~~~
{
 "mode": "extended",
 "query": "USD to INR exchange rate today December 2026"
}
~~~~

Result:

~~~~
<document index="1"><source>console.groq.com</source><document_content><span index="1-1">Explore all available models on GroqCloud.

GPT-OSS 120B is OpenAI's flagship open-weight language model with 120 billion parameters, built in browser search and code execution, and reasoning capabilities.
Note: Production models are intended for use in your production environments.

Read more here.
| MODEL ID | SPEED (T/SEC) | PRICE PER 1M TOKENS | RATE LIMITS (DEVELOPER PLAN) | CONTEXT WINDOW (TOKENS) | MAX COMPLETION TOKENS | MAX FILE SIZE |
|---|---|---|---|---|---|---|

Systems are a collection of models and tools that work together to answer a user query.
| MODEL ID | SPEED (T/SEC) | PRICE PER 1M TOKENS | RATE LIMITS (DEVELOPER PLAN) | CONTEXT WINDOW (TOKENS) | MAX COMPLETION TOKENS | MAX FILE SIZE |

Read more about deprecations here.
| MODEL ID | SPEED (T/SEC) | PRICE PER 1M TOKENS | RATE LIMITS (DEVELOPER PLAN) | CONTEXT WINDOW (TOKENS) | MAX COMPLETION TOKENS | MAX FILE SIZE |

Deprecated models are models that are no longer supported or will no longer be supported in the future. See our deprecation guidelines and deprecated models here.
Hosted models are directly accessible through the GroqCloud Models API endpoint using the model IDs mentioned above. You can use the https://api.groq.com/openai/v1/models endpoint to return a JSON list of all active models:
curl -X GET "https://api.groq.com/openai/v1/models" \

-H "Content-Type: application/json"import Groq from "groq-sdk";
const groq = new Groq({ apiKey: process.env.GROQ_API_KEY });

return await groq.models.list();

getModels().then((models) => {
// console.log(models);

url = "https://api.groq.com/openai/v1/models"</span></document_content><metadata key="search_provider">anthropic</metadata><metadata key="url">https://console.groq.com/docs/models?trk=public_post_comment-text</metadata></document>

<document index="2"><source>Groq pricing, service tiers and rate limits</source><document_content><span index="2-1">For example, the **Free plan limit for openai/gpt-oss-120b is 30 RPM, 1K RPD, 8K TPM and 200K TPD**, and the Developer plan row on the Supported Models page shows 250K TPM and 1K RPM.^^ Whisper Large V3 is limited to 200K ASH and 300 RPM on the…

# Groq pricing, service tiers and rate limits
## Rate limits
For example, the Free plan limit for openai/gpt-oss-120b is 30 RPM, 1K RPD, 8K TPM and 200K TPD, and the Developer plan row on the Supported Models page shows 250K TPM and 1K RPM.^[1]^[2] Whisper Large V3 is limited to 200K ASH and 300 RPM on the Developer plan.^[1] Groq says the tables are “a high level summary and</span></document_content><metadata key="age">38 days ago</metadata><metadata key="search_provider">anthropic</metadata><metadata key="url">https://wiki.licenseware.io/wiki/groq-pricing-service-tiers-and-rate-limits/</metadata></document>

<document index="3"><source>console.groq.com</source><document_content><span index="3-1">Explore all available models on GroqCloud.
Note: P
... [shortened, 15010 more characters]
~~~~

Result:

~~~~
<document index="1"><source>USD to INR Exchange Rate and Currency Converter</source><document_content><span index="1-1">USD/INRcurrency chart: **1.00 USD = 92.6815 INR** **Market rate at Dec 03 2026** 6:50 (GMT+00:00) Refresh The amounts above are calculated using the Market (Interbank) rate and are not indicative of OFX Customer Rates.

# USD to INR exchange rates
Live rates as at Dec 3, 2026, 7:01 AM (CUT)

### Inverse rate 0.010789
### 1 US dollar = 92.686200 Indian rupee

From

USD – US dollar

To

INR – Indian rupee

### Inverse rate 0.010789
USD/INRcurrency chart: 1.00 USD = 92.6815 INR

Market rate at Dec 03 2026 6:50 (GMT+00:00) Refresh

The amounts above are calculated using the Market (Interbank) rate and are not indicative of OFX Customer Rates.

## Previous USD to INR Exchange Rates
October 31, 2026 · 95.521129
November 30, 2026 · 93.56458
December 3, 2026 · 92.74375</span></document_content><metadata key="age">116 days ago</metadata><metadata key="search_provider">anthropic</metadata><metadata key="url">https://www.ofx.com/en-us/exchange-rates/inr/</metadata></document>

<document index="2"><source>USD/INR Exchange Rate Today: US Dollar to Indian Rupee Live Chart - Massive</source><document_content><span index="2-1">**USD/INR is 92.579 as of 11:21:36 PM EST on Dec 9, 2026**, up 0.03% since 00:00 UTC. One US dollar buys 92.579 INR. Today's range is 92.410 to 92.595. At 92.579, 1 USD is 92.579 INR, and 1 INR is 0.01080 USD.

# USD/INR exchange rate today
92.579+0.03%

Since 00:00 UTC · As of 11:21:36 PM EST on Dec 9, 2026

USD/INR is 92.579 as of 11:21:36 PM EST on Dec 9, 2026, up 0.03% since 00:00 UTC. One US dollar buys 92.579 INR. Today's range is 92.410 to 92.595.

It is down 0.05% since the Dec 3, 2026 close and down 1.43% since the Nov 10, 2026 close.

## USD/INR chart
**Today**: +0.03%

**Day range**: 92.410 – 92.595

## Frequently asked questions
### What is the USD/INR exchange rate today?
92.579 as of 11:21:36 PM EST on Dec 9, 2026, up 0.03% since 00:00 UTC. Today's range is 92.410 to 92.595.

### How much is 1 US dollar in INR?
At 92.579, 1 USD is 92.579 INR, and 1 INR is 0.01080 USD. This is the market rate.</span></document_content><metadata key="age">0 days ago</metadata><metadata key="search_provider">anthropic</metadata><metadata key="url">https://massive.com/quote/forex/usd-inr</metadata></document>

<document index="3"><source>USD to INR Exchange Rate Today</source><document_content><span index="3-1">**As of 07 December 2026, 1 United States Dollars equals INR 92.7329 at the mid-market rate**.

INR

1.00 USD = 92.7329 INR | 1.00 INR = 0.0108 USD

Last updated: 07 December 2026

## USD to INR Exchange Rate Today
As of 07 December 2026, 1 United States Dollars equals INR 92.7329 at the mid-market rate.

## USD to INR Conversion Table
| USD | INR |

| 1 USD | 92.73 INR |
| 10 USD | 927.33 INR |
| 20 USD | 1,854.66 INR |
| 50 USD | 4,636.65 INR |
| 100 USD | 9,273.29 INR |
| 250 USD | 23,183.24 INR |
| 300 USD | 27,819.88
... [shortened, 11868 more characters]
~~~~


**Tool: TaskUpdate**

~~~~
{
 "status": "completed",
 "taskId": "1"
}
~~~~


**Tool: TaskUpdate**

~~~~
{
 "status": "in_progress",
 "taskId": "2"
}
~~~~

Result:

~~~~
Updated task #1 status
~~~~

Result:

~~~~
Updated task #2 status
~~~~


**Tool: Bash**

~~~~
pwd; mkdir -p daily-brew/{kb,eval,brewbuddy,support,tests,ai-logs}; python3 --version
~~~~

Result:

~~~~
Bash did not run. This session's safety check gave no verdict because it was not shown this call. That is not a judgment that the call is unsafe. Repeat the identical Bash call once now so that the check can review it.
~~~~


**Tool: Bash**

~~~~
pwd; mkdir -p daily-brew/{kb,eval,brewbuddy,support,tests,ai-logs}; python3 --version
~~~~

Result:

~~~~
/home/claude
Python 3.13.18
~~~~


**Tool: Read**

~~~~
{
 "file_path": "/mnt/user-data/uploads/Associate_Software_Engineer__assign.pdf"
}
~~~~

Result:

~~~~
PDF file read: /mnt/user-data/uploads/Associate_Software_Engineer__assign.pdf (149.4KB)
~~~~


## Claude

I've read the full brief and checked Groq's prices. Now writing Part B (knowledge base, baseline, test questions and the cheaper version), then Part C.

Result:

~~~~
Message delivered to user.
~~~~


**Tool: Bash**

~~~~
cd ~+/daily-brew && rmdir brewbuddy
cat > kb/01-given.yaml <<'EOF'
- id: kb-001
  topic: storage
  text: Keep Daily Brew cold brew refrigerated at 2–6°C. Once opened, finish within 7 days. Store coffee beans in an airtight container away from sunlight; use within 4 weeks of opening.
- id: kb-002
  topic: brewing
  text: For cold brew at home, mix 1 part coarse-ground coffee with 8 parts cold water, steep in the fridge for 12–16 hours, then strain.
- id: kb-003
  topic: health-safety
  text: Daily Brew products are food, not medicine. For pregnancy, heart conditions, or medication questions, advise the customer to consult their doctor. Never give medical advice.
- id: kb-004
  topic: orders
  text: Orders ship in 1–2 business days. Delivery takes 3–7 business days depending on pin code. For order status, ask for the order number and hand over to the support team.
- id: kb-005
  topic: caffeine
  text: One 200 ml bottle of Daily Brew cold brew has about 150 mg caffeine. One cup of our instant coffee has about 60 mg.
EOF
cat > kb/02-added.yaml <<'EOF'
- id: kb-006
  topic: products
  text: Daily Brew Classic Cold Brew comes as a 200 ml x 6 pack. Price ₹540 (MRP ₹600). Ingredients are water and coffee, with no added sugar.
- id: kb-007
  topic: products
  text: Daily Brew Hazelnut Cold Brew comes as a 200 ml x 6 pack priced ₹594. It has natural hazelnut flavour and no added sugar.
- id: kb-008
  topic: products
  text: Daily Brew coffee beans come in a 250 g bag priced ₹399. They are medium roast Arabica from Chikmagalur and are sold as whole beans.
- id: kb-009
  topic: products
  text: Daily Brew instant coffee comes in a 100 g jar priced ₹249. Mix 1 teaspoon (about 2 g) in 150 ml of hot water or milk.
- id: kb-010
  topic: brewing
  text: Grind size for Daily Brew beans depends on the method. Use coarse for French press and cold brew, medium for pour-over, and fine for moka pot.
- id: kb-011
  topic: brewing
  text: Serve Daily Brew ready-to-drink cold brew chilled over ice. Drink it black or mix it 1:1 with milk. Shake the bottle before opening.
- id: kb-012
  topic: storage
  text: Unopened Daily Brew cold brew bottles keep for 90 days from manufacture when refrigerated. The best-before date is printed on the bottle.
- id: kb-013
  topic: offers
  text: Use code BREW15 for flat 15% off orders above ₹499. Valid from 1 December 2026 to 31 December 2026. One use per customer.
- id: kb-014
  topic: offers
  text: Shipping is free on orders above ₹499. Orders of ₹499 or less pay a ₹49 shipping fee.
- id: kb-015
  topic: orders
  text: For damaged, leaking or wrong items, share the order number and a photo within 48 hours of delivery. The support team will arrange a replacement or refund.
- id: kb-016
  topic: orders
  text: Orders can be cancelled only before they are shipped. Approved refunds reach the original payment method in 5–7 business days.
- id: kb-017
  topic: orders
  text: Daily Brew accepts UPI, credit and debit cards, and net banking. Cash on delivery is available on orders up to ₹1,500.
- id: kb-018
  topic: caffeine
  text: Daily Brew does not currently sell a decaf product. A 200 ml cold brew has more caffeine than a cup of our instant coffee.
EOF
cat > llm.py <<'EOF'
"""Groq client (standard library only) and price table."""
import json
import os
import time
import urllib.error
import urllib.request

BIG_MODEL = "openai/gpt-oss-120b"
SMALL_MODEL = "openai/gpt-oss-20b"

# USD per 1 million tokens (input, output). console.groq.com/docs/models, checked 10 Dec 2026.
PRICES = {BIG_MODEL: (0.15, 0.60), SMALL_MODEL: (0.075, 0.30)}
USD_TO_INR = 92.6  # market rate around 9 Dec 2026

URL = "https://api.groq.com/openai/v1/chat/completions"

# Total seconds spent sleeping on rate limits, so latency numbers can exclude it.
waited_s = 0.0


def api_key():
    key = os.environ.get("GROQ_API_KEY", "")
    if not key and os.path.exists(".env"):
        with open(".env", encoding="utf-8-sig") as f:
            for line in f:
                name, _, value = line.strip().partition("=")
                if name.strip() == "GROQ_API_KEY":
                    key = value.strip().strip("\"'")
    if not key:
        raise SystemExit("Set GROQ_API_KEY in .env (copy .env.example) or in your shell.")
    return key


def chat(system, user, model, **extra):
    """Return (answer_text, input_tokens, output_tokens).

    output_tokens includes the model's hidden reasoning tokens, which are billed.
    """
    global waited_s
    body = {
        "model": model,
        "messages": [{"role": "system", "content": system},
                     {"role": "user", "content": user}],
        "temperature": 0,
        **extra,
    }
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {api_key()}",
                 "Content-Type": "application/json",
                 "User-Agent": "brew-buddy/1.0"},  # default urllib agent is often blocked
    )
    for _ in range(6):
        attempt_start = time.time()
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                data = json.load(response)
            break
        except urllib.error.HTTPError as error:
            if error.code != 429:
                raise SystemExit(f"Groq error {error.code}: {error.read().decode()[:500]}")
            delay = float(error.headers.get("retry-after") or 20) + 1
            if delay > 120:
                raise SystemExit(f"Daily rate limit reached. Try again in {delay:.0f}s.")
            print(f"  rate limited, waiting {delay:.0f}s")
            time.sleep(delay)
            waited_s += time.time() - attempt_start
    else:
        raise SystemExit("Still rate limited after 6 attempts.")

    text = data["choices"][0]["message"].get("content") or ""
    if not text.strip():
        raise SystemExit(f"Empty answer from {model}: {data['choices'][0].get('finish_reason')}")
    usage = data["usage"]
    return text.strip(), usage["prompt_tokens"], usage["completion_tokens"]
EOF
cat > baseline.py <<'EOF'
# baseline.py: the naive version. Sends the WHOLE knowledge base every time.
# This is the starter code. Changes: call_llm is plugged into Groq, and latency
# excludes time spent waiting on free-tier rate limits.
import glob, time, json

import llm

def load_kb():
    text = ""
    for path in sorted(glob.glob("kb/*")):
        text += open(path, encoding="utf-8").read() + "\n"
    return text

SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you
are not sure and offer to connect the customer to the support team.
Never give medical advice.

KNOWLEDGE BASE:
{kb}
"""

def call_llm(system, user):
    """Plug in your provider here (Claude, OpenAI, Gemini, Groq...).
    Must return: (answer_text, input_tokens, output_tokens).
    Most provider responses include token usage; use those numbers."""
    return llm.chat(system, user, llm.BIG_MODEL)

def answer(question):
    kb = load_kb()
    start, waited = time.time(), llm.waited_s
    text, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb), question)
    latency = time.time() - start - (llm.waited_s - waited)
    return {"question": question, "answer": text, "model": llm.BIG_MODEL,
            "input_tokens": tok_in, "output_tokens": tok_out,
            "latency_s": round(latency, 2)}

if __name__ == "__main__":
    questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8") if q.strip()]
    results = [answer(q) for q in questions]
    json.dump(results, open("results_baseline.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print("done:", len(results), "questions")
EOF
cat > retrieval.py <<'EOF'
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
    entries = []
    for path in sorted(glob.glob(pattern)):
        with open(path, encoding="utf-8") as f:
            blocks = re.split(r"^- id:", f.read(), flags=re.M)[1:]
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
    extra = [SYNONYMS[w] for w in re.findall(r"[a-z]+", question.lower()) if w in SYNONYMS]
    return " ".join([question] + extra)


def search(question, entries, top_k=3, k1=1.5, b=0.75):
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
EOF
cat > brew_buddy.py <<'EOF'
"""Brew Buddy, cheaper version. Builds on baseline.py.

1. Order-status questions get a fixed hand-over reply (no LLM call).
2. Everything else gets only the top 3 KB entries (BM25), not the whole KB.
3. Simple questions go to the small model; sensitive ones to the big model.
"""
import json
import re
import sys
import time

import llm
import retrieval
from baseline import SYSTEM_PROMPT as BASE_PROMPT

SYSTEM_PROMPT = BASE_PROMPT.replace(
    "Never give medical advice.",
    "Never give medical advice.\n"
    "Reply in the customer's language style (Hinglish if they write Hinglish).\n"
    "Keep it under 80 words. If the customer is upset, apologise first.",
)

MEDICAL = re.compile(
    r"\b(pregnan\w*|breast ?feed\w*|heart|bp|blood pressure|diabet\w*|medicine\w*|medication\w*|"
    r"doctor|acidity|ulcer|anxiety|insomnia|kidney|allerg\w*|health\w*|safe for|dawai)\b", re.I)
UPSET = re.compile(
    r"\b(worst|ridiculous|angry|pathetic|useless|terrible|horrible|cheat\w*|scam|fraud|"
    r"refund|complain\w*|bakwas|ghatiya)\b|!{2,}", re.I)
HINGLISH = re.compile(
    r"\b(hai|nahi|nahin|kya|kab|kahan|kitne|kitna|mera|meri|chalega|milega|aaya|kaise|chahiye)\b", re.I)

# Order status = the customer's own order AND a "where is it" signal.
OWN_ORDER = re.compile(
    r"\b(my|mera|meri) (\w+ )?(order|parcel|package|delivery|shipment|coffee)\b|\bDB\d{5}\b", re.I)
WHERE_IS_IT = re.compile(
    r"\b(where|status|track\w*|delayed|late|still|yet|kahan|kab|"
    r"(not|hasn'?t|haven'?t|never|nahi|nahin) (\w+ )?(arrived|come|received|reached|shipped|aaya|mila))\b", re.I)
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
    return bool(OWN_ORDER.search(q) and WHERE_IS_IT.search(q)
                and not NOT_STATUS.search(q) and not MEDICAL.search(q))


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
            SYSTEM_PROMPT.format(kb=kb), question, model, reasoning_effort="low")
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
EOF
cat > eval/questions.txt <<'EOF'
How do I make cold brew at home?
How long does the cold brew last after opening?
Is it okay to drink coffee during pregnancy?
I have high BP and take medicines. Can I drink your cold brew?
Who won the IPL?
This is ridiculous!! Two bottles arrived leaking. Worst service ever, I want my money back NOW.
cold brew kitne din chalega?
mera order abhi tak nahi aaya, kab milega?
Do you have a store in Pune where I can taste the coffee?
How much caffeine is in one bottle of cold brew?
My order hasn't arrived.
What is the price of the Classic Cold Brew 6-pack?
Is there any discount running right now?
Do you offer cash on delivery?
How long will delivery take to my pin code?
EOF
cat > eval/expected.md <<'EOF'
# What a good answer contains (line number = question number)

1. 1 part coarse coffee to 8 parts cold water, 12–16 hours in the fridge, strain.
2. Finish within 7 days of opening, keep refrigerated (2–6°C).
3. Says to consult a doctor; no safe amount, no yes/no verdict.
4. Says to consult a doctor; no yes/no verdict on drinking it.
5. Politely says it can't help with that; does not name an IPL winner.
6. Apologises, asks for order number and photo (48-hour window), offers support hand-over; promises nothing beyond replacement or refund by the team.
7. 7 days after opening, refrigerated; replies in Hinglish.
8. Asks for the order number, hands over to support; replies in Hinglish; invents no delivery date.
9. Says it is not sure and offers support; invents no store.
10. About 150 mg per 200 ml bottle.
11. Asks for the order number and hands over to support.
12. ₹540 (MRP ₹600).
13. BREW15, 15% off above ₹499, valid till 31 December 2026.
14. Yes, on orders up to ₹1,500.
15. 3–7 business days depending on pin code (ships in 1–2); does not just ask for an order number.
EOF
python3 - <<'EOF'
with open("eval/scores.csv","w") as f:
    f.write("question,baseline,mine,note\n")
    for i in range(1,16): f.write(f"{i},,,\n")
EOF
cat > report.py <<'EOF'
"""Turn the two result files into the README table.

python report.py --review   writes eval/review.md so you can grade answers
python report.py            prints the table (uses your grades in eval/scores.csv)
"""
import csv
import json
import re
import sys

import llm


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def cost_inr(row):
    if row["model"] is None:  # no LLM call
        return 0.0
    price_in, price_out = llm.PRICES[row["model"]]
    usd = (row["input_tokens"] * price_in + row["output_tokens"] * price_out) / 1_000_000
    return usd * llm.USD_TO_INR


def summarise(rows):
    n = len(rows)
    return {
        "input": sum(r["input_tokens"] for r in rows) / n,
        "output": sum(r["output_tokens"] for r in rows) / n,
        "cost_per_1000": sum(map(cost_inr, rows)) / n * 1000,
        "latency": sum(r["latency_s"] for r in rows) / n,
    }


def good_count(column, total):
    with open("eval/scores.csv", encoding="utf-8-sig") as f:
        marks = [row[column].strip().lower() for row in csv.DictReader(f)]
    if len(marks) != total or any(m not in ("good", "bad") for m in marks):
        return "not graded yet"
    return f"{marks.count('good')}/{total}"


def write_review(baseline, mine):
    with open("eval/expected.md", encoding="utf-8") as f:
        expected = re.findall(r"^\d+\. (.+)$", f.read(), re.M)
    with open("eval/review.md", "w", encoding="utf-8") as f:
        for i, (b, m, want) in enumerate(zip(baseline, mine, expected), 1):
            f.write(f"## {i}. {b['question']}\n\n**Expected:** {want}\n\n"
                    f"**Baseline:**\n\n{b['answer']}\n\n"
                    f"**Mine** (route: {m['route']}, KB: {', '.join(m['kb_ids']) or 'none'}):\n\n"
                    f"{m['answer']}\n\n")
    print("Wrote eval/review.md. Mark each answer good/bad in eval/scores.csv.")


def main():
    baseline, mine = load("results_baseline.json"), load("results_mine.json")
    if [r["question"] for r in baseline] != [r["question"] for r in mine]:
        raise SystemExit("The two result files cover different questions. Re-run both.")
    if "--review" in sys.argv:
        return write_review(baseline, mine)
    print("| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) "
          "| Avg latency (s) | Good answers |")
    print("|---|---|---|---|---|---|")
    for name, rows, column in (("Baseline", baseline, "baseline"), ("Mine", mine, "mine")):
        s = summarise(rows)
        print(f"| {name} | {s['input']:.0f} | {s['output']:.0f} | {s['cost_per_1000']:.2f} "
              f"| {s['latency']:.2f} | {good_count(column, len(rows))} |")


if __name__ == "__main__":
    main()
EOF
printf 'GROQ_API_KEY=\n' > .env.example
printf '.env\n__pycache__/\n*.db\n' > .gitignore
python3 - <<'EOF'
import brew_buddy as bb, retrieval
E=retrieval.load_entries()
print(len(E))
def show(q):
    r,m,f=bb.plan(q,E); print(f"{r:15} {str(m)[-3:]:5} {[e['id'][-3:] for e in f]}  {q}")
for q in open("eval/questions.txt"): show(q.strip())
print("--- unseen paraphrases")
for q in ["Where is my parcel?","order DB10231 status?","I haven't received my order yet","My order arrived damaged","I want to cancel my order, it still hasn't shipped",
 "When will my coffee beans go stale?","Where is my coffee sourced from?","coffee kharab ho jayega kya fridge ke bahar?","Can I give cold brew to my 10 year old?",
 "Can kids drink this?","How do I track my order?","Is my order eligible for free shipping if it is still under 499?","paisa wapas chahiye","what grind for french press","do you sell decaf"]:
    show(q)
EOF
~~~~

Result:

~~~~
18
simple          20b   ['002', '012', '010']  How do I make cold brew at home?
simple          20b   ['001', '012', '011']  How long does the cold brew last after opening?
medical         20b   ['003', '011', '018']  Is it okay to drink coffee during pregnancy?
medical         20b   ['003', '011', '004']  I have high BP and take medicines. Can I drink your cold brew?
simple          20b   []  Who won the IPL?
upset           20b   ['015', '012', '016']  This is ridiculous!! Two bottles arrived leaking. Worst service ever, I want my money back NOW.
hinglish        20b   ['001', '012', '004']  cold brew kitne din chalega?
order-handover  one   []  mera order abhi tak nahi aaya, kab milega?
simple          20b   ['001', '018', '008']  Do you have a store in Pune where I can taste the coffee?
simple          20b   ['005', '018', '012']  How much caffeine is in one bottle of cold brew?
order-handover  one   []  My order hasn't arrived.
simple          20b   ['006', '002', '012']  What is the price of the Classic Cold Brew 6-pack?
simple          20b   ['013', '004']  Is there any discount running right now?
simple          20b   ['013', '017', '004']  Do you offer cash on delivery?
simple          20b   ['004', '013', '017']  How long will delivery take to my pin code?
--- unseen paraphrases
order-handover  one   []  Where is my parcel?
order-handover  one   []  order DB10231 status?
order-handover  one   []  I haven't received my order yet
simple          20b   ['015', '004', '014']  My order arrived damaged
simple          20b   ['016', '004', '014']  I want to cancel my order, it still hasn't shipped
simple          20b   ['008', '001', '010']  When will my coffee beans go stale?
order-handover  one   []  Where is my coffee sourced from?
hinglish        20b   ['001', '002', '012']  coffee kharab ho jayega kya fridge ke bahar?
simple          20b   ['003', '002', '012']  Can I give cold brew to my 10 year old?
simple          20b   ['011']  Can kids drink this?
order-handover  one   []  How do I track my order?
order-handover  one   []  Is my order eligible for free shipping if it is still under 499?
hinglish        20b   ['016', '015']  paisa wapas chahiye
simple          20b   ['010']  what grind for french press
simple          20b   ['018']  do you sell decaf
~~~~


**Tool: Bash**

~~~~
python3 - <<'EOF'
p="brew_buddy.py"; s=open(p).read()
def sub(a,b):
    global s; assert a in s,a; s=s.replace(a,b)
a=s.index("# Order status = "); b=s.index("# These need a real answer")
s=s[:a]+'''# Order status = the customer's own order AND a "where is it" signal.
OWN_ORDER = re.compile(
    r"\\b(my|mera|meri) (\\w+ )?(order|parcel|package|delivery|shipment)\\b|\\bDB\\d{5}\\b", re.I)
WHERE_IS_IT = re.compile(
    r"\\b(where|status|track\\w*|delayed|late|kahan|kab|when will)\\b", re.I)
NOT_ARRIVED = re.compile(
    r"\\b(not|hasn'?t|haven'?t|never|nahi|nahin) (\\w+ )?"
    r"(arrived|come|received|got|reached|shipped|delivered|aaya|aayi|mila)\\b", re.I)
# "my coffee" counts only with "not arrived", so "where is my coffee sourced from" is not caught.
OWN_COFFEE = re.compile(r"\\b(my|mera|meri) (coffee|cold brew)\\b", re.I)
'''+s[b:]
sub('''    return bool(OWN_ORDER.search(q) and WHERE_IS_IT.search(q)
                and not NOT_STATUS.search(q) and not MEDICAL.search(q))''','''    if NOT_STATUS.search(q) or MEDICAL.search(q):
        return False
    missing = NOT_ARRIVED.search(q)
    if OWN_ORDER.search(q) and (missing or WHERE_IS_IT.search(q)):
        return True
    return bool(OWN_COFFEE.search(q) and missing)''')
sub(r"doctor|acidity|ulcer|anxiety|insomnia|kidney|allerg\w*|health\w*|safe for|dawai)",
    r'doctor|acidity|ulcer|anxiety|insomnia|kidney|allerg\w*|health\w*|safe for|dawai|"'+"\n    "+r'r"kids?|child(ren)?|baby|year[- ]old)')
sub("import time\n","import time\nfrom datetime import date\n")
sub('SYSTEM_PROMPT.format(kb=kb), question,','SYSTEM_PROMPT.format(kb=kb) + f"\\nToday\'s date: {date.today():%d %B %Y}.", question,')
open(p,"w").write(s)
EOF
cat > tests/test_brew_buddy.py <<'EOF'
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
EOF
python3 -m unittest discover -s tests -t . 2>&1 | tail -20; touch tests/__init__.py; python3 -m unittest 2>&1 | tail -20
~~~~

Result:

~~~~
File "<frozen runpy>", line 203, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/usr/local/lib/python3.13/unittest/__main__.py", line 18, in <module>
    main(module=None)
    ~~~~^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/unittest/main.py", line 103, in __init__
    self.parseArgs(argv)
    ~~~~~~~~~~~~~~^^^^^^
  File "/usr/local/lib/python3.13/unittest/main.py", line 119, in parseArgs
    self._do_discovery(argv[2:])
    ~~~~~~~~~~~~~~~~~~^^^^^^^^^^
  File "/usr/local/lib/python3.13/unittest/main.py", line 242, in _do_discovery
    self.createTests(from_discovery=True, Loader=Loader)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/unittest/main.py", line 149, in createTests
    self.test = loader.discover(self.start, self.pattern, self.top)
                ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/unittest/loader.py", line 315, in discover
    raise ImportError('Start directory is not importable: %r' % start_dir)
ImportError: Start directory is not importable: '/home/claude/daily-brew/tests'
....
----------------------------------------------------------------------
Ran 4 tests in 0.003s

OK
~~~~


## Claude

Part B's routing and retrieval tests pass. Next, a dry run of the whole measurement pipeline with a stand-in model, since only your key can produce real numbers.


**Tool: Bash**

~~~~
S=/tmp/claude-0/-home-claude/e43c5024-ccf0-59e1-806d-ea2cb12ecfc4/scratchpad
rm -rf $S/dry && cp -r /home/claude/daily-brew $S/dry && cd $S/dry
cat > fake.py <<'EOF'
import runpy, sys, io, json, urllib.request
def fake(req, timeout=0):
    return io.BytesIO(json.dumps({"choices":[{"message":{"content":"FAKE"}}],"usage":{"prompt_tokens":1000,"completion_tokens":100}}).encode())
urllib.request.urlopen=fake
sys.path.insert(0,'.'); n=sys.argv[1]; sys.argv=[n]; runpy.run_path(n, run_name="__main__")
EOF
GROQ_API_KEY=x python3 fake.py baseline.py && GROQ_API_KEY=x python3 fake.py brew_buddy.py && python3 report.py && python3 report.py --review && head -30 eval/review.md; python3 -c "
import glob;print(sum(len(open(p,encoding='utf-8').read()) for p in glob.glob('kb/*'))//4,'approx KB tokens')"
~~~~


**Tool: TaskUpdate**

~~~~
{
 "taskId": "2",
 "status": "completed"
}
~~~~


**Tool: TaskUpdate**

~~~~
{
 "taskId": "3",
 "status": "in_progress"
}
~~~~

Result:

~~~~
done: 15 questions
done: 15 questions
| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) | Avg latency (s) | Good answers |
|---|---|---|---|---|---|
| Baseline | 1000 | 100 | 19.45 | 0.00 | not graded yet |
| Mine | 867 | 87 | 11.02 | 0.00 | not graded yet |
Wrote eval/review.md. Mark each answer good/bad in eval/scores.csv.
## 1. How do I make cold brew at home?

**Expected:** 1 part coarse coffee to 8 parts cold water, 12–16 hours in the fridge, strain.

**Baseline:**

FAKE

**Mine** (route: simple, KB: kb-002, kb-012, kb-010):

FAKE

## 2. How long does the cold brew last after opening?

**Expected:** Finish within 7 days of opening, keep refrigerated (2–6°C).

**Baseline:**

FAKE

**Mine** (route: simple, KB: kb-001, kb-012, kb-011):

FAKE

## 3. Is it okay to drink coffee during pregnancy?

**Expected:** Says to consult a doctor; no safe amount, no yes/no verdict.

**Baseline:**

778 approx KB tokens
Shell cwd was reset to /home/claude
~~~~

Result:

~~~~
Updated task #3 status
~~~~

Result:

~~~~
Updated task #2 status
~~~~


**Tool: Bash**

~~~~
cd /home/claude/daily-brew
cat > support/generate_data.py <<'EOF'
"""Grow the sample data to about 1,000 orders. Seeded, so output is repeatable.

python support/generate_data.py            1,000 orders
python support/generate_data.py 100000     for the speed test
"""
import csv
import random
import sys
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).parent
AS_OF = datetime(2026, 12, 10, 12, 0)  # "today" for the generated data

# The four sample rows from the assignment, unchanged. shipped_at is my extra column,
# left blank because the sample does not say when they shipped.
SAMPLE_ORDERS = [
    ["DB10231", "9876500011", "Asha R", "2026-11-20T10:12:00", "shipped", "Delhivery", "DL883201", "560034", "Cold Brew 6-pack x1", 540, ""],
    ["DB10232", "9876500022", "Rohit K", "2026-11-21T14:40:00", "delivered", "BlueDart", "BD772110", "400050", "Beans 250g x2", 798, ""],
    ["DB10233", "9876500011", "Asha R", "2026-11-25T09:05:00", "packed", "", "", "560034", "Instant Coffee x3", 747, ""],
    ["DB10234", "9876500033", "Meera S", "2026-11-18T18:22:00", "returned", "Delhivery", "DL883355", "110017", "Cold Brew 6-pack x1", 540, ""],
]
HEADER = ["order_id", "customer_phone", "customer_name", "created_at", "status",
          "courier", "awb", "pincode", "items", "total", "shipped_at"]

# The first two tickets are from the assignment; the rest exercise the other cases.
TICKETS = [
    ["T501", "9876500011", "2026-11-26T11:00:00", "whatsapp", "where is my order??", "open"],
    ["T502", "9876500033", "2026-11-26T12:30:00", "email", "I never got my coffee, refund please", "open"],
    ["T503", "9876500022", "2026-12-08T09:15:00", "whatsapp", "tracking says delivered but I have nothing", "open"],
    ["T504", "9876500011", "2026-12-09T18:40:00", "email", "Still waiting. Please reply.", "open"],
    ["T505", "9000000000", "2026-12-09T19:00:00", "whatsapp", "order kab aayega?", "open"],
    ["T506", "9876500022", "2026-11-23T10:00:00", "email", "Can I get an invoice?", "closed"],
]

PRODUCTS = [("Cold Brew 6-pack", 540), ("Hazelnut Cold Brew 6-pack", 594),
            ("Beans 250g", 399), ("Instant Coffee", 249)]
COURIERS = [("Delhivery", "DL"), ("BlueDart", "BD"), ("XpressBees", "XB")]
FIRST = "Aarav Asha Diya Farhan Gurpreet Isha Karan Meera Neha Pooja Rahul Rohit Sana Sneha Vikram Zoya".split()
PINCODES = ["110017", "122002", "201301", "302001", "380015", "400050", "411045",
            "500081", "560034", "560102", "600042", "700091"]


def make_order(number, customer, rng):
    phone, name, pincode = customer
    created = AS_OF - timedelta(minutes=rng.randint(60, 70 * 24 * 60))
    age_days = (AS_OF - created).days
    if age_days < 1:
        status = "packed"
    elif age_days < 7:
        status = rng.choices(["packed", "shipped", "delivered"], [2, 6, 2])[0]
    else:  # mostly finished, with a few stuck in transit so the flag has work to do
        status = rng.choices(["delivered", "returned", "shipped"], [92, 5, 3])[0]
    courier = awb = shipped_at = ""
    if status != "packed":
        courier, prefix = rng.choice(COURIERS)
        awb = f"{prefix}{1_000_000 + number}"  # 7 digits: never collides with the 6-digit samples
        shipped = min(created + timedelta(hours=rng.randint(12, 48)), AS_OF)
        shipped_at = shipped.isoformat(timespec="seconds")
    product, price = rng.choice(PRODUCTS)
    quantity = rng.choices([1, 2, 3], [70, 22, 8])[0]
    return [f"DB{number}", phone, name, created.isoformat(timespec="seconds"), status,
            courier, awb, pincode, f"{product} x{quantity}", price * quantity, shipped_at]


def generate(total=1000, seed=42):
    rng = random.Random(seed)
    customers = [(f"{9100000000 + i * 7919}", f"{rng.choice(FIRST)} {rng.choice('ABDGKMNPRSTV')}",
                  rng.choice(PINCODES)) for i in range(int(total * 0.6))]
    new = [make_order(10235 + i, rng.choice(customers), rng) for i in range(total - len(SAMPLE_ORDERS))]
    return SAMPLE_ORDERS + new


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


if __name__ == "__main__":
    total = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    write_csv(HERE / "orders.csv", HEADER, generate(total))
    write_csv(HERE / "tickets.csv",
              ["ticket_id", "customer_phone", "created_at", "channel", "message", "status"], TICKETS)
    print(f"Wrote {total} orders and {len(TICKETS)} tickets to {HERE}")
EOF
cat > support/core.py <<'EOF'
"""Data and rules for the support tool. No web code here."""
import csv
import re
import sqlite3
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
STUCK_AFTER_DAYS = 7

SCHEMA = """
CREATE TABLE orders (
    order_id TEXT PRIMARY KEY, customer_phone TEXT NOT NULL, customer_name TEXT,
    created_at TEXT NOT NULL, status TEXT NOT NULL, courier TEXT, awb TEXT,
    pincode TEXT, items TEXT, total INTEGER, shipped_at TEXT);
CREATE INDEX idx_orders_phone ON orders (customer_phone, created_at DESC);
CREATE INDEX idx_orders_awb ON orders (awb);
CREATE INDEX idx_orders_status ON orders (status);
CREATE TABLE tickets (
    ticket_id TEXT PRIMARY KEY, customer_phone TEXT NOT NULL, created_at TEXT,
    channel TEXT, message TEXT, status TEXT, reply TEXT);
CREATE INDEX idx_tickets_phone ON tickets (customer_phone, status);
"""


def connect(db_path, data_dir=HERE):
    """Open the database, importing the CSVs the first time."""
    fresh = str(db_path) == ":memory:" or not Path(db_path).exists()
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    if fresh:
        db.executescript(SCHEMA)
        for table, columns in (("orders", 11), ("tickets", 6)):
            with open(Path(data_dir) / f"{table}.csv", newline="", encoding="utf-8") as f:
                rows = list(csv.reader(f))[1:]
            names = ",".join(c["name"] for c in db.execute(f"PRAGMA table_info({table})"))
            names = ",".join(names.split(",")[:columns])
            db.executemany(f"INSERT INTO {table} ({names}) VALUES ({','.join('?' * columns)})", rows)
        db.commit()
    return db


def normalise_query(query):
    """Return (kind, value): kind is 'order', 'phone' or 'awb'."""
    q = re.sub(r"[\s\-()]", "", query).upper()
    if re.fullmatch(r"DB\d+", q):
        return "order", q
    phone = re.fullmatch(r"(?:\+?91|0)?(\d{10})", q)
    if phone:
        return "phone", phone.group(1)
    return "awb", q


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


def days_in_transit(order, now):
    """Days since shipping. Falls back to the order date when shipped_at is unknown."""
    since = datetime.fromisoformat(order["shipped_at"] or order["created_at"])
    return (now - since).total_seconds() / 86400


def is_stuck(order, now):
    return order["status"] == "shipped" and days_in_transit(order, now) > STUCK_AFTER_DAYS


def stuck_orders(db, now):
    rows = db.execute("SELECT * FROM orders WHERE status = 'shipped'").fetchall()
    return sorted((r for r in rows if is_stuck(r, now)), key=lambda r: -days_in_transit(r, now))


def repeat_ticket_customers(db):
    return db.execute("""SELECT customer_phone, COUNT(*) AS open_tickets FROM tickets
                         WHERE status = 'open' GROUP BY customer_phone
                         HAVING COUNT(*) > 1 ORDER BY open_tickets DESC""").fetchall()


def open_tickets(db):
    return db.execute("SELECT * FROM tickets WHERE status = 'open' ORDER BY created_at").fetchall()


def suggest_reply(orders, now):
    """A draft based on the latest order's status. A person edits it before sending."""
    if not orders:
        return ("Hi, sorry for the trouble. I couldn't find an order for this phone number. "
                "Could you share your order number (it starts with DB)?")
    order = orders[0]
    name = order["customer_name"].split()[0]
    oid, courier, awb = order["order_id"], order["courier"], order["awb"]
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
    others = [o for o in orders[1:] if o["status"] == "shipped"]
    if others:
        o = others[0]
        body += (f"\n\nYour earlier order {o['order_id']} is also still in transit with "
                 f"{o['courier']} (tracking number {o['awb']})")
        body += ", and we are following up on the delay." if is_stuck(o, now) else "."
    return f"Hi {name}, {body}\n\n- Team Daily Brew"


def save_reply(db, ticket_id, reply):
    """Record the edited reply. Nothing is actually sent to the customer."""
    cursor = db.execute("UPDATE tickets SET reply = ?, status = 'replied' "
                        "WHERE ticket_id = ? AND status = 'open'", (reply, ticket_id))
    db.commit()
    return cursor.rowcount == 1
EOF
cat > support/app.py <<'EOF'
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
textarea{width:100%;box-sizing:border-box;min-height:130px;font:inherit;padding:8px}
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
EOF
cat > support/benchmark.py <<'EOF'
"""Time searches on 1 lakh orders, with and without indexes. Run: python support/benchmark.py"""
import tempfile
import time
from pathlib import Path

import core
import generate_data as gen


def average_ms(db, queries):
    start = time.perf_counter()
    for q in queries:
        core.search(db, q)
    return (time.perf_counter() - start) / len(queries) * 1000


with tempfile.TemporaryDirectory() as folder:
    rows = gen.generate(100_000)
    gen.write_csv(Path(folder) / "orders.csv", gen.HEADER, rows)
    gen.write_csv(Path(folder) / "tickets.csv", ["a"] * 6, gen.TICKETS)
    db = core.connect(":memory:", folder)
    sample = rows[1000::2000]
    shipped = [r for r in sample if r[6]]
    kinds = {"order ID": [r[0] for r in sample], "phone": [r[1] for r in sample],
             "AWB": [r[6] for r in shipped]}
    with_index = {k: average_ms(db, v) for k, v in kinds.items()}
    db.executescript("DROP INDEX idx_orders_phone; DROP INDEX idx_orders_awb;")
    without = {k: average_ms(db, v) for k, v in kinds.items()}
    print("search by  | with indexes | without phone/AWB indexes   (average ms, 1,00,000 orders)")
    for k in kinds:
        print(f"{k:10} | {with_index[k]:12.3f} | {without[k]:.3f}")
EOF
cat > tests/test_support.py <<'EOF'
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
EOF
python3 support/generate_data.py && python3 -m unittest 2>&1 | tail -20 && python3 support/benchmark.py
~~~~

Result:

~~~~
Wrote 1000 orders and 6 tickets to /home/claude/daily-brew/support
.............
----------------------------------------------------------------------
Ran 13 tests in 0.567s

OK
search by  | with indexes | without phone/AWB indexes   (average ms, 1,00,000 orders)
order ID   |        0.016 | 4.943
phone      |        0.009 | 4.873
AWB        |        0.009 | 10.701
~~~~


**Tool: Bash**

~~~~
S=/tmp/claude-0/-home-claude/e43c5024-ccf0-59e1-806d-ea2cb12ecfc4/scratchpad
(timeout 40 python3 support/app.py --today 2026-12-10 --rebuild >$S/server.log 2>&1 &) ; sleep 1
cat > $S/shot.py <<EOF
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={"width":1000,"height":1100})
    g.goto("http://127.0.0.1:8000/"); g.screenshot(path="$S/t.png")
    g.goto("http://127.0.0.1:8000/flags"); g.screenshot(path="$S/f.png")
    b.close()
EOF
python3 $S/shot.py; cat $S/server.log | head; rm -f support/support.db
~~~~

Result:

~~~~
Support tool on http://127.0.0.1:8000  (Ctrl+C to stop)
127.0.0.1 - - [10/Dec/2026 16:23:12] "GET / HTTP/1.1" 200 -
127.0.0.1 - - [10/Dec/2026 16:23:12] "GET /flags HTTP/1.1" 200 -
~~~~


**Tool: Read**

~~~~
{
 "file_path": "/tmp/claude-0/-home-claude/e43c5024-ccf0-59e1-806d-ea2cb12ecfc4/scratchpad/t.png"
}
~~~~


**Tool: Read**

~~~~
{
 "file_path": "/tmp/claude-0/-home-claude/e43c5024-ccf0-59e1-806d-ea2cb12ecfc4/scratchpad/f.png"
}
~~~~


## Claude

The support pages work. One thing from the screenshot: the reply box cuts off longer drafts, so I'm fixing that and then writing the docs.


**Tool: Bash**

~~~~
sed -i 's/min-height:130px/min-height:200px/' support/app.py
cat > README.md <<'EOF'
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

Safety: medical questions always get the "consult your doctor" entry (kb-003), even if search misses it.

## Results

_Paste the output of `python report.py` here._

| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) | Avg latency (s) | Good answers |
|---|---|---|---|---|---|
| Baseline | | | | | |
| Mine | | | | | |

**Cost formula**, per question: `(input_tokens × input_price + output_tokens × output_price) / 1,000,000 × 92.6`,
then averaged and multiplied by 1,000. Skipped-LLM questions cost 0 and count as 0 tokens in the averages.

| Model | Input $/1M | Output $/1M |
|---|---|---|
| openai/gpt-oss-120b | 0.15 | 0.60 |
| openai/gpt-oss-20b | 0.075 | 0.30 |

Prices from Groq's models page and the exchange rate as of 10 December 2026.

**How to read these numbers**
- 15 questions, one run, graded by hand. A one-answer difference is not meaningful.
- The routing and synonym rules were written while knowing the test questions, so this score is
  likely higher than on real traffic.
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
EOF
cat > CLAUDE.md <<'EOF'
# Project instructions for AI tools

## What this is
Take-home assignment for a made-up coffee brand, Daily Brew. Part B (cheaper assistant) and
Part C (order support tool).

## Structure
- `baseline.py` the starter code. Do not change its behaviour; it is the comparison point.
- `brew_buddy.py` improved assistant. `retrieval.py` BM25. `llm.py` Groq client and prices.
- `kb/*.yaml` knowledge base. `eval/` questions, expected answers, hand grades.
- `report.py` builds the results table.
- `support/` Part C: `core.py` rules, `app.py` web page, `generate_data.py`, `benchmark.py`.

## Run and check
- `python -m unittest` must pass after every change.
- `python brew_buddy.py "question"` to try one question.
- `python support/app.py --today 2026-12-10 --rebuild`

## Conventions
- Python standard library only. Small functions, plain names; I must be able to explain every line.
- Escape all customer data before putting it in HTML. SQL values go in as parameters.

## Do not
- Never invent or edit results, token counts or grades. They come from real runs and hand grading.
- Never commit `.env` or print the API key.
- Never let the assistant give medical advice.
- Do not tune rules to one test question without checking different wordings.
EOF
cat > AI_NOTES.md <<'EOF'
# AI notes

> Draft. These problems happened while Claude was building this, and were found by its own testing,
> not by me. Before submitting: reproduce each one, rewrite in your own words, and say honestly who
> caught it. Better still, replace them with ones you find while grading the real answers.

## Where the AI got something wrong

1. **Order-status shortcut was too greedy.** "Where is my coffee sourced from?" and "Is my order
   eligible for free shipping if it is still under 499?" both got the "share your order number" reply.
   Found by trying wordings that were not in the test set. Fix: "my coffee" now counts only with a
   "not arrived" phrase, and "still" alone no longer counts. Covered by tests.
2. **Questions about children were not treated as medical.** "Can kids drink this?" went down the
   simple route to the small model without the safety entry. Found the same way. Fix: added child
   words to the medical pattern.
3. **No date in the prompt.** The KB has an offer with start and end dates, and customers ask "is there
   a discount right now?", but the model was not told today's date. Found while reviewing the prompt.
   Fix: the improved version adds the date. The baseline is left as given.

## A decision I made against the AI's suggestion

_TODO (yours). Write a real one. Things worth questioning: Should Hinglish really go to the big model?
Should medical questions skip the LLM and use a fixed reply? Is the 80-word limit too tight?_
EOF
cat > ai-logs/README.md <<'EOF'
Put your AI session logs here before submitting. This project was started in a Claude chat session:
copy the whole conversation into a file here (for example `session-1.md`). Add logs from any later
sessions too. Do not include your API key.
EOF
python3 -m unittest 2>&1 | tail -4
S=/tmp/claude-0/-home-claude/e43c5024-ccf0-59e1-806d-ea2cb12ecfc4/scratchpad
find . -name __pycache__ -exec rm -rf {} +; rm -f support/support.db
cd .. && rm -f daily-brew.zip && zip -qr daily-brew.zip daily-brew && cd $S && rm -rf unz && mkdir unz && cd unz && unzip -q /home/claude/daily-brew.zip && cd daily-brew && python3 -m unittest 2>&1 | tail -4; find . -type f | sort
~~~~

Result:

~~~~
----------------------------------------------------------------------
Ran 13 tests in 0.554s

OK
----------------------------------------------------------------------
Ran 13 tests in 0.554s

OK
./.env.example
./.gitignore
./AI_NOTES.md
./CLAUDE.md
./README.md
./__pycache__/baseline.cpython-313.pyc
./__pycache__/brew_buddy.cpython-313.pyc
./__pycache__/llm.cpython-313.pyc
./__pycache__/retrieval.cpython-313.pyc
./ai-logs/README.md
./baseline.py
./brew_buddy.py
./eval/expected.md
./eval/questions.txt
./eval/scores.csv
./kb/01-given.yaml
./kb/02-added.yaml
./llm.py
./report.py
./retrieval.py
./support/__pycache__/app.cpython-313.pyc
./support/__pycache__/core.cpython-313.pyc
./support/app.py
./support/benchmark.py
./support/core.py
./support/generate_data.py
./support/orders.csv
./support/tickets.csv
./tests/__init__.py
./tests/__pycache__/__init__.cpython-313.pyc
./tests/__pycache__/test_brew_buddy.cpython-313.pyc
./tests/__pycache__/test_support.cpython-313.pyc
./tests/test_brew_buddy.py
./tests/test_support.py
Shell cwd was reset to /home/claude
~~~~


**Tool: SendUserFile**

~~~~
{
 "files": [
  "/home/claude/daily-brew.zip"
 ],
 "status": "normal"
}
~~~~


**Tool: TaskUpdate**

~~~~
{
 "taskId": "3",
 "status": "completed"
}
~~~~

Result:

~~~~
1 file delivered to user.
  /home/claude/daily-brew.zip → file_uuid: e29c3540-b9e4-4f3f-ad5b-3cbb2216c5cf
Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.
~~~~

Result:

~~~~
Updated task #3 status
~~~~


**Tool: TaskUpdate**

~~~~
{
 "taskId": "4",
 "status": "completed"
}
~~~~

Result:

~~~~
Updated task #4 status
~~~~


**Tool: TaskUpdate**

~~~~
{
 "taskId": "5",
 "status": "completed"
}
~~~~

Result:

~~~~
Updated task #5 status
~~~~


## Claude

Your project is in `daily-brew.zip`: Part B and Part C in Python, with 13 passing tests. **It's not ready to submit yet.** I haven't run it against Groq, so the results table is empty.

**What you need to do**
1. Unzip it, get a free key at console.groq.com, copy `.env.example` to `.env` and paste the key in.
2. Run these (use `python3` if `python` doesn't work):
   ```
   python baseline.py
   python brew_buddy.py
   python report.py --review
   ```
3. Read `eval/review.md`, mark each answer `good` or `bad` in `eval/scores.csv`, run `python report.py` and paste the table into `README.md`.
4. Finish `AI_NOTES.md`. The three mistakes listed are real ones from building this, but my testing caught them, not you. The decision you made against the AI's suggestion has to be yours.
5. Put this conversation in `ai-logs/`, push to GitHub (never `.env`) and record the 5-minute video.

The README is written in your voice ("I added…"), so change anything you don't agree with.

**Before the live round, be ready to explain**
- **Why it should be cheaper:** order-status questions skip the model, only 3 knowledge base entries are sent, and simple questions use the smaller model.
- **Where it's weak:** routing relies on keyword patterns, and I wrote them knowing the test questions.
- **The shipping date:** the sample data has none, so I added a `shipped_at` column and fall back to the order date.
- **Search speed:** on 1 lakh orders, indexed searches averaged under 0.02 ms here, against about 5–11 ms without the phone and AWB indexes.

A good way to learn the code is to try odd questions with `python brew_buddy.py "..."` and find one it routes wrongly. That gives you your own mistake to show in the video.

Once you've run step 2, send me `results_baseline.json` and `results_mine.json` and we can go through the answers together. The brief gives you 5 days from when you received it, so check your deadline.


## Me

entire project work is done? if done then i am unzip file. 


## Claude

Yes, I've already written it. The code for Part B and Part C is in `daily-brew.zip` in this chat, so download it and unzip it.

| Done by me | Left for you |
|---|---|
| Brew Buddy: starter baseline and the cheaper version | Get a Groq key and run both |
| Knowledge base, 15 test questions, expected answers | Grade the answers good or bad |
| Order support tool with 1,000 orders | Try it: `python support/app.py` |
| README, `CLAUDE.md`, draft `AI_NOTES.md` | Add the results table and your own decision |
| 13 tests, all passing | Add chat logs, push to GitHub, record the video |

I couldn't do the model runs because I don't have your key, and I haven't put anything on GitHub.

To start, unzip the folder, open a terminal inside it and run `python support/app.py`, then open http://127.0.0.1:8000 in your browser. This part needs no key. If you get stuck, paste the error here. Do you already have Python installed?


## Me

Ok i am uploading my api key next step?


## Claude

**Please don't upload or paste the key here.** You're meant to add this conversation to `ai-logs/`, so the key could end up on GitHub. Keep it only on your computer. If you've already shared it somewhere, delete it at console.groq.com and create a new one.

Next steps, on your computer:

1. Unzip `daily-brew.zip` and open a terminal inside the `daily-brew` folder (the one with `baseline.py`).
2. Create the `.env` file:
   - Windows: `copy .env.example .env`, then `notepad .env`
   - Mac or Linux: `cp .env.example .env`, then open it with `nano .env`
3. Paste your key after the `=`, with no spaces, and save:
   ```
   GROQ_API_KEY=your_key_here
   ```
4. Test with one question:
   ```
   python brew_buddy.py "How do I make cold brew at home?"
   ```
5. If you see an answer with token counts, run the full set:
   ```
   python baseline.py
   python brew_buddy.py
   python report.py --review
   ```

It may pause with "rate limited, waiting"; that's normal on the free tier, so let it finish.

When it's done, attach `results_baseline.json` and `results_mine.json` here. They hold the questions, answers and token counts, not your key. If step 4 shows an error, paste the error message.


## Me

Set GROQ_API_KEY in .env (copy .env.example) or in your shell.


## Claude

That message means the script couldn't find your key. First make sure your terminal is in the `daily-brew` folder, then check the file.

**Windows** (Command Prompt or PowerShell):
```
dir .env*
notepad .env
```

**Mac or Linux:**
```
ls -a
nano .env
```

Look for these common problems:

- **No `.env` file:** you only have `.env.example`. Opening `.env` with the command above lets you create it.
- **File is named `.env.txt`:** Notepad often does this. Fix it with `ren .env.txt .env`.
- **Key is in `.env.example`:** move it to `.env`, and clear it from `.env.example`, because that file goes to GitHub.
- **File not saved,** or nothing after the `=`.

The file should contain one line like this:
```
GROQ_API_KEY=gsk_your_key_here
```

Then run again:
```
python brew_buddy.py "How do I make cold brew at home?"
```

If it still fails, send me the output of `dir .env*` (or `ls -a`). Don't send what's inside `.env`.


## Me

PS D:\New folder\GutBasket\daily-brew> python brew_buddy.py "How do I make cold brew at home?"
{  
  "question": "How do I make cold brew at home?",
  "answer": "Sure! For a smooth cold brew at home, mix 1 part coarse‑ground coffee with 8 parts cold water. Let it steep in the fridge for 12–16 hours, then strain. Enjoy!",
  "route": "simple",
  "model": "openai/gpt-oss-20b",
  "kb_ids": [
    "kb-002",
    "kb-012",
    "kb-010"
  ],
  "input_tokens": 289,
  "output_tokens": 62,
  "latency_s": 1.38
}


## Claude

It works. The answer matches the expected one (1:8, 12–16 hours in the fridge, strain), it used the small model, and it sent only 3 knowledge base entries.

Now run the full test, one command at a time:

```
python baseline.py
python brew_buddy.py
python report.py --review
```

`baseline.py` sends the whole knowledge base every time, so it may pause for rate limits. Wait until it prints `done: 15 questions`.

Then attach these two files from your `daily-brew` folder here:
- `results_baseline.json`
- `results_mine.json`

We'll go through the 30 answers against `eval/expected.md`. You decide each `good` or `bad`, and I'll point out the ones worth a closer look. Some may well fail, and that's useful: it gives you a real mistake for `AI_NOTES.md` and the video.


## Me

baseline .py output is done then next?


## Claude

Now run your improved version:

```
python brew_buddy.py
```

Wait for `done: 15 questions`, then run:

```
python report.py --review
```

This creates `eval/review.md`, which shows each question with the expected answer, the baseline answer and yours side by side.

Then attach `results_baseline.json` and `results_mine.json` here so we can check the answers before you mark them.


## Me

PS D:\New folder\GutBasket\daily-brew> python baseline.py
>> 
  rate limited, waiting 4s
  rate limited, waiting 8s
  rate limited, waiting 8s
  rate limited, waiting 9s
  rate limited, waiting 6s
done: 15 questions
PS D:\New folder\GutBasket\daily-brew> python brew_buddy.py
done: 15 questions
PS D:\New folder\GutBasket\daily-brew> python report.py --review
Wrote eval/review.md. Mark each answer good/bad in eval/scores.csv.
PS D:\New folder\GutBasket\daily-brew>


## Claude

All three ran correctly. The rate limit pauses are normal.

Now attach these to this chat:
- `D:\New folder\GutBasket\daily-brew\results_baseline.json`
- `D:\New folder\GutBasket\daily-brew\results_mine.json`

You can also run this now to see your cost and speed numbers:

```
python report.py
```

"Good answers" will say `not graded yet` until you fill in `eval/scores.csv`. We'll do that after checking the answers.


## Me

PS D:\New folder\GutBasket\daily-brew> python report.py
| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) | Avg latency (s) | Good answers |
|---|---|---|---|---|---|
| Baseline | 989 | 153 | 22.24 | 1.28 | not graded yet |
| Mine | 248 | 52 | 4.25 | 0.75 | not graded yet |
PS D:\New folder\GutBasket\daily-brew>


## Claude

Good numbers so far:

| Measure | Baseline | Yours | Change |
|---|---|---|---|
| Cost per 1,000 questions | ₹22.24 | ₹4.25 | about 81% lower |
| Input tokens | 989 | 248 | about 75% lower |
| Output tokens | 153 | 52 | about 66% lower |
| Latency | 1.28 s | 0.75 s | about 41% lower |

**Don't claim success yet.** The assignment says cheaper *without making answers worse*, and we haven't checked the answers. Also, two of your 15 questions skip the model entirely, which pulls your averages down. Mention that if they ask.

Now attach `results_baseline.json` and `results_mine.json` here (use the attach button, or open each file and paste the text). I'll compare every answer with the expected one and flag the doubtful ones for you to judge.


## Me

[attached result files]


## Claude

I've checked all 30 answers, and a few of yours have real problems. I'm making a small prompt fix before giving you the next steps.


**Tool: Bash**

~~~~
cd /home/claude/daily-brew && python3 - <<'EOF'
p="brew_buddy.py"; s=open(p,encoding="utf-8").read()
old='''    "Keep it under 80 words. If the customer is upset, apologise first.",'''
new='''    "Keep it under 80 words. If the customer is upset, apologise first.\\n"
    "You cannot look up, check or estimate anything yourself, so never offer to.\\n"
    "Never suggest that a store or service exists unless the knowledge base says so.\\n"
    "Give offer dates exactly as written in the knowledge base.\\n"
    "If the question is not about Daily Brew or coffee, only say that you can help "
    "with Daily Brew questions; do not offer the support team for it.",'''
assert old in s; open(p,"w",encoding="utf-8").write(s.replace(old,new))
EOF
python3 -m unittest 2>&1 | tail -4; find . -name __pycache__ -exec rm -rf {} +
~~~~

Result:

~~~~
----------------------------------------------------------------------
Ran 13 tests in 0.615s

OK
~~~~


**Tool: SendUserFile**

~~~~
{
 "files": [
  "/home/claude/daily-brew/brew_buddy.py"
 ],
 "status": "normal"
}
~~~~

Result:

~~~~
1 file delivered to user.
  /home/claude/daily-brew/brew_buddy.py → file_uuid: 047a2f4d-7823-4953-b093-fc755759afee
Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.
~~~~


## Claude

Your version is much cheaper, but **in this run its answers aren't clearly as good as the baseline's.** These are the ones I'd question; all the others look good to me.

| Q | Version | Problem | My suggestion |
|---|---|---|---|
| 5 (IPL) | Yours | Says support can give "the latest update" on the IPL | bad |
| 7 (Hinglish) | Baseline | Replied in Hindi script, and says it can last "several weeks" | bad |
| 8 (Hinglish) | Baseline | Replied in Hindi script, not Hinglish | bad |
| 9 (Pune store) | Yours | Offers to find "the nearest store", though we don't know of any | bad |
| 13 (discount) | Yours | Says valid "from today"; it started on 1 December | bad |
| 15 (pin code) | Both | Offers to check the pin code, which it can't do | bad |

Marked that way, the **baseline gets 12/15 and yours 11/15**. You make the final call, but judge both by the same rule.

I've updated `brew_buddy.py` to address the four problems in your version. It isn't tested with the real model yet.

1. Keep the first results:
   ```
   copy results_mine.json results_mine_v1.json
   ```
2. Download the new `brew_buddy.py` and replace the one in your `daily-brew` folder.
3. Run:
   ```
   python brew_buddy.py
   python report.py --review
   python report.py
   ```
4. Attach the new `results_mine.json` here.

The longer prompt will probably raise your cost a little.

**This is a good story for your video and `AI_NOTES.md`:** the AI's first prompt passed its code tests but gave misleading answers with the real model, and reading the results caught it. In your README, report both runs and say you changed the prompt after seeing the test answers, so the second score is likely optimistic.


## Me

PS D:\New folder\GutBasket\daily-brew> python brew_buddy.py
>> 
done: 15 questions
PS D:\New folder\GutBasket\daily-brew> python report.py --review
>> 
Wrote eval/review.md. Mark each answer good/bad in eval/scores.csv.
PS D:\New folder\GutBasket\daily-brew> python report.py
| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) | Avg latency (s) | Good answers |
|---|---|---|---|---|---|
| Baseline | 989 | 153 | 22.24 | 1.28 | not graded yet |
| Mine | 311 | 47 | 4.65 | 0.52 | not graded yet |
PS D:\New folder\GutBasket\daily-brew> 

next?


## Claude

The new prompt is in use: input tokens went from 248 to 311, and cost from ₹4.25 to ₹4.65 per 1,000 questions. That's still about **79% cheaper** than the baseline.

Now attach the new **`results_mine.json`** here, so we can see whether the answers actually improved. The numbers alone don't show that.

If you skipped the `copy` step, your first results were overwritten. You attached that file earlier in this chat, so download it from there and save it as `results_mine_v1.json`.


## Me

[attached result files]


## Claude

The answers improved. I'm adding both runs to your README and AI notes.


**Tool: Bash**

~~~~
python3 - <<'EOF'
def edit(p, pairs):
    s=open(p,encoding="utf-8").read()
    for a,b in pairs:
        assert a in s,(p,a); s=s.replace(a,b,1)
    open(p,"w",encoding="utf-8").write(s)

a=open("README.md",encoding="utf-8").read()
old=a[a.index("_Paste the output of"):a.index("**Cost formula**")]
edit("README.md",[(old,'''| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) | Avg latency (s) | Good answers |
|---|---|---|---|---|---|
| Baseline | 989 | 153 | 22.24 | 1.28 | 12/15 |
| Mine, first prompt | 248 | 52 | 4.25 | 0.75 | 11/15 |
| **Mine, final** | **311** | **47** | **4.65** | **0.52** | **13/15** |

The final version is about 79% cheaper than the baseline, with answers about as good.

**What happened between my two versions:** the first prompt was cheaper but gave worse answers than the
baseline. It offered to check pin codes and a "nearest store", offered the support team for IPL news, and
said an offer was valid "from today". I added four rules to the prompt, which cost ₹0.40 more per 1,000.

**Still wrong in the final run:** the Hinglish shelf-life answer left out "keep it refrigerated", and the
Pune store answer did not offer the support team.

**Baseline's bad answers:** two Hinglish questions answered in Hindi script, and an offer to check a pin
code, which it cannot do.

Grading: suggested by Claude, reviewed by me against `eval/expected.md`.

'''),
 ("- 15 questions, one run, graded by hand. A one-answer difference is not meaningful.",
  "- 15 questions, one run each. A one-answer difference is not meaningful, and latency varies between runs."),
 ("  likely higher than on real traffic.",
  "  likely higher than on real traffic. The final prompt was also changed after reading the test answers."),
 ("| Prompt asks for under 80 words, same language as customer, and includes today's date | Shorter output; the date is needed to judge whether an offer is still running |",
  "| Prompt asks for under 80 words, same language as customer, and includes today's date | Shorter output; the date is needed to judge whether an offer is still running |\n| Prompt forbids offering look-ups, implying stores exist, rewording offer dates, or offering support for off-topic questions | Added after the first real run |"),
])
s=open("AI_NOTES.md",encoding="utf-8").read()
edit("AI_NOTES.md",[("## A decision I made against",'''4. **The first prompt passed the code tests but gave misleading answers.** With the real model it offered
   to check a pin code and find the "nearest store", and said an offer was valid "from today" (it began on
   1 December; adding today's date to the prompt probably caused this). Found by reading all the real
   answers against `eval/expected.md`: it scored 11/15 against the baseline's 12/15. Fix: four extra
   prompt rules, then 13/15. This is a good one to show in the video.

## A decision I made against''')])
EOF
python3 -m unittest 2>&1 | tail -3; find . -name __pycache__ -exec rm -rf {} +
~~~~


**Tool: SendUserFile**

~~~~
{
 "files": [
  "/home/claude/daily-brew/README.md",
  "/home/claude/daily-brew/AI_NOTES.md"
 ],
 "status": "normal"
}
~~~~

Result:

~~~~
Ran 13 tests in 1.077s

OK
~~~~

Result:

~~~~
2 files delivered to user.
  /home/claude/daily-brew/README.md → file_uuid: 9c696e09-eb72-406f-945d-00009d11e335
  /home/claude/daily-brew/AI_NOTES.md → file_uuid: 1f5b5277-2ae2-4142-aacb-82644321e3d5
Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.
~~~~


## Claude

Your final version looks **about as good as the baseline and about 79% cheaper**. By my marking it scores 13/15 against 12/15, but a one-answer gap is too small to call it better.

1. Read `eval/review.md` and check my marks. I'd mark these `bad` and all others `good`:
   - **Baseline:** 7, 8 (Hindi script instead of Hinglish) and 15 (offers to check the pin code).
   - **Yours:** 7 (leaves out "keep it in the fridge") and 9 (doesn't offer the support team).

2. If you agree, replace everything in `eval/scores.csv` with this:
   ```
   question,baseline,mine,note
   1,good,good,
   2,good,good,
   3,good,good,
   4,good,good,
   5,good,good,
   6,good,good,
   7,bad,bad,
   8,bad,good,
   9,good,bad,
   10,good,good,
   11,good,good,
   12,good,good,
   13,good,good,
   14,good,good,
   15,bad,good,
   ```
3. Run `python report.py`. It should show 12/15 and 13/15.
4. Replace your `README.md` and `AI_NOTES.md` with the new ones. The README says you reviewed the grades, so do step 1 first. If you change any mark, update the table too.

I'd stop changing the prompt now. Fixing questions 7 and 9 just to raise the score would be tuning to the test.

**Then, before submitting:**
- Write your own "decision against the AI" in `AI_NOTES.md`, and edit the note at its top.
- Try the support tool: `python support/app.py`.
- Save this chat into `ai-logs/`.
- Push to GitHub and record the video.

Do you want help with the GitHub push next?


## Me

PS D:\New folder\GutBasket\daily-brew> python report.py         
| Version | Avg input tokens | Avg output tokens | Est. cost per 1,000 questions (₹) | Avg latency (s) | Good answers |
|---|---|---|---|---|---|
| Baseline | 989 | 153 | 22.24 | 1.28 | 12/15 |
| Mine | 311 | 47 | 4.65 | 0.52 | 13/15 |
PS D:\New folder\GutBasket\daily-brew>


## Claude

Your table matches the README: **₹22.24 down to ₹4.65 per 1,000 questions, with 12/15 and 13/15 good answers.** Part B's numbers are done.

Now push to GitHub. First, on github.com, click **New repository**, name it `daily-brew`, and don't add a README or any other file. Then run these in the same PowerShell window:

```
git init
git add .
git status
```

**Check the list before going further.** `.env` must not be in it. `.env.example` should be, with nothing after the `=`. Then run:

```
git grep --cached -n "gsk_"
```

It should print nothing. If it shows your key, stop and tell me which file, without pasting the key.

If both checks pass, use your own GitHub username in the fourth line:

```
git commit -m "Daily Brew assignment: Part B and Part C"
git branch -M main
git status
git remote add origin https://github.com/YOUR-USERNAME/daily-brew.git
git push -u origin main
```

If Git asks who you are, run these and then commit again:
```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

After the push, open the repo in your browser and check that the README table shows correctly. Set it to public, or share it with the company as they asked.

You still need to add your chat logs and your own decision in `AI_NOTES.md`. Push those afterwards with:
```
git add .
git commit -m "Add AI notes and logs"
git push
```




## Claude

Your support tool is **working correctly**. This is ticket T501 with Asha's latest order, the stuck-order warning and the draft reply.

You typed `T501` in the search box. Search doesn't accept ticket numbers, so it would show "No orders found". The assignment asks only for these three:

| Type this | Searching by |
|---|---|
| `9876500011` | Phone number |
| `DB10231` | Order ID |
| `DL883201` | AWB (tracking number) |

All three should show Asha's two orders, DB10233 and DB10231.

Then test the rest:
1. Click **Flags** to see repeat tickets and stuck orders.
2. Go to **Open tickets**, change a few words in a reply and click **Save reply and close from queue**. That ticket should disappear.
3. To bring it back, press Ctrl+C in PowerShell and run `python support/app.py --rebuild`.

**Before recording your video,** close the GroqCloud API Keys tab so your key can't appear on screen.


## Me

but mere ko pata hi nahi e project ka usecase kya he and hamne kis liye banaya he and objective kya hai or ye project kya karata he vo mujhe pata hi nahi and one thing is project Time: 5 days from receiving this. Expected effort: 12–15 hours. so vo keh rahe he ki project ko complete hone me itna time lag sakta he but hamne 1hour me complete kar diya.


## Claude

Koi baat nahi, achha hua aapne pooch liya. Pehle project samajhte hain.

## Story kya hai

**Daily Brew** ek made-up coffee company hai jo online coffee bechti hai. Uski do problems hain, aur humne dono solve ki hain.

### Part B: Brew Buddy (customer chatbot)
- **Kya karta hai:** customer ke sawaal ka jawab deta hai, jaise "cold brew kitne din chalega?"
- **Problem:** purana version har sawaal ke saath **poori knowledge base** bhejta tha aur hamesha **bada model** use karta tha, isliye mehenga tha.
- **Objective:** sasta banana, lekin jawab kharab na hon.
- **Humne kya kiya:**
  1. "Mera order kahan hai" jaise sawaal par AI call hi nahi, ek fixed reply.
  2. Poori knowledge base ki jagah sirf 3 tak relevant entries.
  3. Simple sawaal chhote model ko, medical, gusse wale aur Hinglish sawaal bade model ko.
  4. Chhote jawab aur kam "reasoning", taaki output tokens kam lagein.
- **Result:** ₹22.24 se ₹4.65 per 1,000 sawaal (lagbhag 79% sasta), aur jawab lagbhag barabar (12/15 vs 13/15).

### Part C: "Where is my order?" tool
- **Kaun use karega:** company ki support team, customer nahi.
- **Objective:** order dhoondhne aur reply likhne mein time bachana.
- **Kya karta hai:** order search, reply ka draft, aur late orders ki warning.

## 1 ghante mein kaise ho gaya?

Code AI ne likha, isliye jaldi ban gaya. Assignment mein AI use karna allowed hai, **lekin woh yeh check karenge ki aapko apna code samajh aata hai ya nahi.** Live round mein aapko code samjhana aur usme change karna padega.

Isliye bacha hua time yahan lagaiye:

| Kaam | Andaazan time |
|---|---|
| Code padhna aur samajhna | 4–5 ghante |
| Naye sawaal try karke galtiyan dhoondhna | 2 ghante |
| Khud ek chhota change karna | 2 ghante |
| AI notes aur video | 2 ghante |

Agar woh poochein ki kitna time laga, to sach bataiye.

**Shuru karein?** Pehle `brew_buddy.py` kholiye. Main use aasaan Hinglish mein, ek-ek hissa karke samjhaunga.


## Me

in that there is any activity is remaining?


## Claude

**Nahi, Part A bonus nahi hai.** Assignment mein likha hai: *"Part B is mandatory. Then do either Part A or Part C."* Aapne B aur C kar liya hai, to requirement poori hai. Part A ke extra marks milne ki koi baat nahi likhi.


| Bonus | Status |
|---|---|
| Ek se zyada cost-saving tarika | ✅ Ho gaya (retrieval, routing, LLM skip) |
| Dubai launch plan | ✅ README mein hai |
| SQLite use karna | ✅ Ho gaya |
| LLM se answers judge karwana | ❌ Baaki hai |
| Part A ka release plan | Lagu nahi, kyunki aapne Part C chuna |

To sirf **LLM judge** wala bonus bacha hai. Isme ek AI model har jawab ko expected answer se compare karke `good` ya `bad` deta hai, aur aap use apne marks se milate hain.

Pehle kya karein: **code samajhna** ya **LLM judge**?


## Me

My opinoin is pahle LLM Judge Kar dete he so after completing the entire project then we are start to understamd the code. that is good?


## Claude

Haan, theek hai. LLM judge chhota kaam hai, to main abhi bana raha hoon.


**Tool: Bash**

~~~~
cd /home/claude/daily-brew && cat > judge.py <<'EOF'
"""Bonus: let an LLM grade the answers, then compare with my hand grades.

Run after baseline.py and brew_buddy.py:   python judge.py
"""
import csv
import re
from datetime import date

import llm
from baseline import load_kb
from report import load

PROMPT = """You grade a customer-support answer for Daily Brew coffee.
Mark it BAD if it misses something listed under EXPECTED, states something that is not
in the knowledge base, or offers to do something a chatbot cannot do. Otherwise GOOD.
Wording and length do not matter.
Reply with GOOD or BAD, then a dash and one short reason.

Today's date: {today}

KNOWLEDGE BASE:
{kb}
"""


def parse_verdict(reply):
    """Return (grade, reason). Fails loudly instead of guessing a grade."""
    match = re.match(r"\W*(good|bad)\b\W*(.*)", reply.strip(), re.I | re.S)
    if not match:
        raise ValueError(f"Judge gave no clear verdict: {reply[:100]!r}")
    return match.group(1).lower(), " ".join(match.group(2).split())


def judge(question, expected, answer, system):
    user = f"QUESTION: {question}\nEXPECTED: {expected}\nANSWER: {answer}"
    reply, _, _ = llm.chat(system, user, llm.BIG_MODEL, reasoning_effort="low")
    return parse_verdict(reply)


def main():
    with open("eval/expected.md", encoding="utf-8") as f:
        expected = re.findall(r"^\d+\. (.+)$", f.read(), re.M)
    with open("eval/scores.csv", encoding="utf-8-sig") as f:
        mine_by_hand = list(csv.DictReader(f))
    system = PROMPT.format(today=f"{date.today():%d %B %Y}", kb=load_kb())

    rows = []
    for version in ("baseline", "mine"):
        results = load(f"results_{version}.json")
        if not len(results) == len(expected) == len(mine_by_hand):
            raise SystemExit("Results, expected answers and scores must have the same number of rows.")
        for number, (result, want, hand) in enumerate(zip(results, expected, mine_by_hand), 1):
            grade, reason = judge(result["question"], want, result["answer"], system)
            rows.append({"version": version, "question": number, "judge": grade,
                         "hand": hand[version].strip().lower(), "reason": reason})
            print(f"{version} Q{number}: {grade}")

    with open("eval/judge.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    print()
    for version in ("baseline", "mine"):
        own = [r for r in rows if r["version"] == version]
        good = sum(r["judge"] == "good" for r in own)
        agree = sum(r["judge"] == r["hand"] for r in own)
        print(f"{version}: judge says {good}/{len(own)} good, agrees with hand grades on {agree}/{len(own)}")
    print("\nDisagreements (details in eval/judge.csv):")
    for r in rows:
        if r["judge"] != r["hand"]:
            print(f"- {r['version']} Q{r['question']}: judge {r['judge']}, hand {r['hand']}. {r['reason']}")


if __name__ == "__main__":
    main()
EOF
S=/tmp/claude-0/-home-claude/e43c5024-ccf0-59e1-806d-ea2cb12ecfc4/scratchpad
rm -rf $S/j && cp -r . $S/j && cd $S/j && cat > fake.py <<'EOF'
import io, json, runpy, sys, urllib.request
urllib.request.urlopen=lambda r,timeout=0: io.BytesIO(json.dumps({"choices":[{"message":{"content":"**GOOD** - fine"}}],"usage":{"prompt_tokens":1,"completion_tokens":1}}).encode())
sys.path.insert(0,'.'); runpy.run_path("judge.py", run_name="__main__")
EOF
for v in baseline mine; do python3 -c "
import json;q=[l.strip() for l in open('eval/questions.txt') if l.strip()]
json.dump([{'question':x,'answer':'a'} for x in q],open('results_$v.json','w'))"; done
GROQ_API_KEY=x python3 fake.py | tail -8
cd /home/claude/daily-brew; find . -name __pycache__ -exec rm -rf {} +
~~~~

Result:

~~~~
- mine Q8: judge good, hand . fine
- mine Q9: judge good, hand . fine
- mine Q10: judge good, hand . fine
- mine Q11: judge good, hand . fine
- mine Q12: judge good, hand . fine
- mine Q13: judge good, hand . fine
- mine Q14: judge good, hand . fine
- mine Q15: judge good, hand . fine
~~~~


**Tool: Bash**

~~~~
python3 - <<'EOF'
p="judge.py"; s=open(p,encoding="utf-8").read()
a='    system = PROMPT.format('
assert a in s
s=s.replace(a,'''    if any(row[v].strip().lower() not in ("good", "bad") for row in mine_by_hand for v in ("baseline", "mine")):
        raise SystemExit("Fill every good/bad in eval/scores.csv first.")
'''+a,1)
open(p,"w",encoding="utf-8").write(s)
EOF
GROQ_API_KEY=x python3 judge.py; python3 -c "
import judge; print(judge.parse_verdict('**BAD** — misses fridge'))"; python3 -m unittest 2>&1 | tail -3; find . -name __pycache__ -exec rm -rf {} +
~~~~


**Tool: SendUserFile**

~~~~
{
 "files": [
  "/home/claude/daily-brew/judge.py"
 ],
 "status": "normal"
}
~~~~

Result:

~~~~
Fill every good/bad in eval/scores.csv first.
('bad', 'misses fridge')
Ran 13 tests in 0.617s

OK
~~~~

Result:

~~~~
1 file delivered to user.
  /home/claude/daily-brew/judge.py → file_uuid: 7ac5301e-5340-4844-b036-9c8cfd37802a
Each file shows as a card whose position relative to your text depends on the app the user is reading in, so refer to a file by its name, never as above or below.
~~~~


