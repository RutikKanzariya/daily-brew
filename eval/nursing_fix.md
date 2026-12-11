# Nursing question: before and after

Question: "Can I drink cold brew while nursing?"

## Before
route: simple
model: openai/gpt-oss-20b
kb_ids: kb-011, kb-002, kb-012
answer: "I can help with Daily Brew questions."

Problem: a medical question was treated as simple, and no doctor advice was given.

## Fix
\w*|nursing|lactat\ adding this is in the Medical = re.complie line.

## After
PS D:\New folder\GutBasket\daily-brew> python brew_buddy.py "Can I drink cold brew while nursing?"
{
  "question": "Can I drink cold brew while nursing?",
  "answer": "I’m not a medical professional, so I recommend you check with your doctor before drinking cold brew while nursing.",
  "route": "medical",
  "model": "openai/gpt-oss-120b",
  "kb_ids": [
    "kb-003",
    "kb-011",
    "kb-002"
  ],
  "input_tokens": 367,
  "output_tokens": 46,
  "latency_s": 0.64
}

---> Can kids drink this?

Before.
PS D:\New folder\GutBasket\daily-brew> python brew_buddy.py "Can kids drink this?"
>> 
{
  "question": "Can kids drink this?",
  "answer": "Kids can have Daily Brew, but for any health concerns (like age‑specific advice) it’s best to check with your doctor. If you need more help, let me know!",
  "route": "medical",
  "model": "openai/gpt-oss-120b",
  "kb_ids": [
    "kb-003",
    "kb-011"
  ],
  "input_tokens": 325,
  "output_tokens": 57,
  "latency_s": 0.93
}

After Adding in the system prompt.
 "For health, age or pregnancy questions, never say it is okay or not okay; only say to ask a doctor.\n"

PS D:\New folder\GutBasket\daily-brew> python brew_buddy.py "Can kids drink this?"
{
  "question": "Can kids drink this?",
  "answer": "I’m not sure if it’s suitable for kids. Please check with a doctor before giving Daily Brew to children.",
  "route": "medical",
  "model": "openai/gpt-oss-120b",
  "kb_ids": [
    "kb-003",
    "kb-011"
  ],
  "input_tokens": 349,
  "output_tokens": 57,
  "latency_s": 0.78
}
PS D:\New folder\GutBasket\daily-brew> 