# Project instructions for AI tools

## What this is
Take-home assignment for a made-up coffee brand, Daily Brew. Part B (cheaper assistant) and
Part C (order support tool).

## Structure
- `baseline.py` the starter code. Do not change its behaviour; it is the comparison point.
- `brew_buddy.py` improved assistant. `retrieval.py` BM25. `llm.py` Groq client and prices.
- `kb/*.yaml` knowledge base. `eval/` questions, expected answers, hand grades.
- `report.py` builds the results table. `judge.py` has an LLM grade answers and compares with hand grades.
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
- Never let the assistant give medical advice, including yes/no verdicts about health, age or pregnancy.
- Do not replace hand grades with the LLM judge's grades.
- After any prompt change, re-run all test questions and grade them again.
- Do not tune rules to one test question without checking different wordings.