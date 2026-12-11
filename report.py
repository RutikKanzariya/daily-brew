"""Turn the two result files into the README table.

python report.py --review   writes eval/review.md so you can grade answers
python report.py            prints the table (uses your grades in eval/scores.csv)
"""
import csv #read evaluation score from the CSV File
import json # Load JSON Result
import re  #Extracts expected ans. using RegEX
import sys # Reads command-line arg.

import llm # Our LLM Module Import.

# LOAD JSON File --> Python Objects.
def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

# Calc. the estimated API COST of 1 question in INR.
def cost_inr(row):
    if row["model"] is None:  # no LLM call
        return 0.0
    # These are used to calc actual cost per Question. based on 2 model("openai/gpt-oss-20b" and "openai/gpt-oss-120b")
    price_in, price_out = llm.PRICES[row["model"]]
    usd = (row["input_tokens"] * price_in + row["output_tokens"] * price_out) / 1_000_000
    return usd * llm.USD_TO_INR

# Calc the AVG. performance metrics for a collection of question.
# return 4 Metrics.
def summarise(rows):
    n = len(rows) # total ques.
    return {
        "input": sum(r["input_tokens"] for r in rows) / n,
        "output": sum(r["output_tokens"] for r in rows) / n,
        "cost_per_1000": sum(map(cost_inr, rows)) / n * 1000,
        "latency": sum(r["latency_s"] for r in rows) / n,
    }

# Count howmany are marked good by a human evalutor.
def good_count(column, total):
    with open("eval/scores.csv", encoding="utf-8-sig") as f:
        marks = [row[column].strip().lower() for row in csv.DictReader(f)]
        # DictReader --> reads CSV ROWS as a dictionary
        # '''
        #     baseline,mine
        #     good,good
        #     bad,good 

        #     --> Convert to
        #     {
        #     "baseline" : "good"
        #     "mine":"good"
        #     }
        # '''
    if len(marks) != total or any(m not in ("good", "bad") for m in marks):
        return "not graded yet"
    return f"{marks.count('good')}/{total}"

# This fun. creates a markdown file where we can compare ans. from our Baseline and mine.
def write_review(baseline, mine):
    # Load Expected ans.
    with open("eval/expected.md", encoding="utf-8") as f:
        expected = re.findall(r"^\d+\. (.+)$", f.read(), re.M)
    # Create the REVIEW.md
    with open("eval/review.md", "w", encoding="utf-8") as f:
        for i, (b, m, want) in enumerate(zip(baseline, mine, expected), 1):
            # i - que number b - baseline res, m - mine res, want - expected.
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
