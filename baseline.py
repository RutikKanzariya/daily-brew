# baseline.py: the naive version. Sends the WHOLE knowledge base every time.
# This is the starter code. Changes: call_llm is plugged into Groq, and latency
# excludes time spent waiting on free-tier rate limits.
import glob, time, json

import llm

def load_kb():
    text = ""
    for path in sorted(glob.glob("kb/*")):
        # Used to read the entire Files of KB Folders. and convert it to lambda text. 
        text += open(path, encoding="utf-8").read() + "\n"
    return text

SYSTEM_PROMPT = """You are Brew Buddy, 
the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, 
say you are not sure and offer to connect the customer to the support team.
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
    # if we are removing the (llm.waited_s - waited) this part then it aslo added the rate limit time.
    return {"question": question, "answer": text, "model": llm.BIG_MODEL,
            "input_tokens": tok_in, "output_tokens": tok_out,
            "latency_s": round(latency, 2)}

if __name__ == "__main__":
    questions = [q.strip() for q in open("eval/questions.txt", encoding="utf-8") if q.strip()]
    results = [answer(q) for q in questions]
    json.dump(results, open("results_baseline.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    print("done:", len(results), "questions")
