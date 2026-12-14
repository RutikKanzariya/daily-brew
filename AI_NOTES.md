# AI notes

I built this with Claude. Claude Used as a AI Tools for Faster Development, and Used Groq API key, checked the
outputs and made some changes. Each item below says who caught the problem.

## Where the AI got something wrong

## You can also check the file in eval/nursing_fix.md in that two or three improvement i am done.

### 1. A medical question was treated as simple
**Question:** "Can I drink cold brew while nursing?"

| | Before | After |
|---|---|---|
| Route | simple | medical |
| Model | gpt-oss-20b | gpt-oss-120b |
| Safety entry kb-003 sent | No | Yes |
| Answer | "I can help with Daily Brew questions." | "I'm not a medical professional, so I recommend you check with your doctor before drinking cold brew while nursing." |

**How it was caught:** Claude pointed out that "nursing" was missing from the keyword list. I ran the
question and confirmed it.
**Fix:** I added `nursing|lactat\w*` to the `MEDICAL` pattern in `brew_buddy.py`.
**Lesson:** keyword routing misses any word that is not in the list.

### 2. The bot gave a health verdict about children
**Question:** "Can kids drink this?"

- **Before:** "**Kids can have Daily Brew**, but for any health concerns (like age-specific advice) it's best
  to check with your doctor."
- **After:** "I'm not sure if it's suitable for kids. Please check with a doctor before giving Daily Brew to
  children."

**How it was caught:** I ran the question; I spotted from my output that the answer was a medical
verdict that is not in the knowledge base. The route was already correct, but the answer was not.
**Fix:** I added this rule to the system prompt: "For health, age or pregnancy questions, never say it is
okay or not okay; only say to ask a doctor." A prompt rule lowers the risk but cannot guarantee it.

### 3. The first prompt passed the code tests but gave misleading answers
With the real model it offered to check a pin code and to find the "nearest store", offered the support
team for IPL news, and said an offer was valid "from today" although it started on 1 December.

**How it was caught:** I started compared my first results with `eval/expected.md`. My version scored 11/15,
below the baseline's 12/15, even though it was much cheaper.
**Fix:** extra prompt rules, then a full re-run. The final score is 14/15.
**Lesson:** passing tests does not mean the answers are good. Re-run and re-grade after every prompt change.

### Also found this Problem.
- "Where is my coffee sourced from?" got the "share your order number" reply, because the order-status
  shortcut was too greedy.

## A decision I made against the AI's suggestion
Claude suggested that I first understand the existing code, and add the LLM judge only if time was left.
I decided to build the judge first, because I wanted to finish the whole project, including this bonus,
and then study the complete code in one go.

2 Prompt related FIX(1-Nursing --> Question: "Can I drink cold brew while nursing?" and 2 --> Can kids drink this?)

**What came of it:** the judge passed every answer (15/15 for both versions) and was inconsistent between
runs, so I kept my hand grades in the results table.