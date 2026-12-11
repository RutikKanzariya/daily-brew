"""
Bonus: let an LLM grade the answers, then compare with my hand grades.

Run after baseline.py and brew_buddy.py:   python judge.py

Question + expected + Answer --> Big Model --> GOOD OR BAD --> Compare with our Marks.
Result will be stored on the judge.csv

"""
import csv
import re
from datetime import date

import llm
from baseline import load_kb  # load coffee-support base from baseline.
from report import load # Load JSON File using the function from report.py.

PROMPT = """
        You grade a customer-support answer for Daily Brew coffee.
        Mark it BAD if it misses something listed under EXPECTED, states something that is not
        in the knowledge base, or offers to do something a chatbot cannot do. Otherwise GOOD.
        Wording and length do not matter.
        Reply with GOOD or BAD, then a dash and one short reason.

        Today's date: {today}

        KNOWLEDGE BASE:{kb}
"""

# Used to extract the grade and reason from the LLMs response.
def parse_verdict(reply):
    """Return (grade, reason). Fails loudly instead of guessing a grade."""
    match = re.match(r"\W*(good|bad)\b\W*(.*)", reply.strip(), re.I | re.S)
    # reply = "GOOD - The answer is accurate."
    if not match:
        raise ValueError(f"Judge gave no clear verdict: {reply[:100]!r}")
    return match.group(1).lower(), " ".join(match.group(2).split())
# match.group(1).lower() -> converts GOOD -> good


# Send the que. , expected answer, bot response to a larger LLM for evaluation.
def judge(question, expected, answer, system):
    user = f"QUESTION: {question}\nEXPECTED: {expected}\nANSWER: {answer}"
    reply, _, _ = llm.chat(system, user, llm.BIG_MODEL, reasoning_effort="low") # first - _ receive ip tokens and _ op/completions tokens. 
    return parse_verdict(reply)


def main():
    # Load expected answer.
    with open("eval/expected.md", encoding="utf-8") as f:
        expected = re.findall(r"^\d+\. (.+)$", f.read(), re.M)
    # Load Human evaluation scores. 
    with open("eval/scores.csv", encoding="utf-8-sig") as f:
        mine_by_hand = list(csv.DictReader(f))
    if any(row[v].strip().lower() not in ("good", "bad") for row in mine_by_hand for v in ("baseline", "mine")):
        raise SystemExit("Fill every good/bad in eval/scores.csv first.")
    # Prepare the system prompt.
    system = PROMPT.format(today=f"{date.today():%d %B %Y}", kb=load_kb())

    rows = []
    # Evaluate Baseline and MY Implemention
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
