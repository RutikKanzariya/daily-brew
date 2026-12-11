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
USD_TO_INR = 92.6  # market rate 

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
    # **extra  -- pass additional keyword arguments 
    """Return (answer_text, input_tokens, output_tokens).

    output_tokens includes the model's hidden reasoning tokens, which are billed.
    """
    # '''
    # Prompt + Question --> JSON --> send to Groq --> Groq responding(answer) then receive token 
    # '''
    global waited_s
    body = {
        "model": model, # name of the model 
        "messages": [{"role": "system", "content": system},
                    #  system Defines the AI's behaviour
                     {"role": "user", "content": user}],
                    #  Contains the user's question
        "temperature": 0, #Controls randomness in the model's output.
        **extra,
    }
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        # why encode? --> convert json data into bytes. Because HTTP requests transmit request data as bytes.
        headers={"Authorization": f"Bearer {api_key()}",
                 "Content-Type": "application/json",
                 "User-Agent": "brew-buddy/1.0"},  # default urllib agent is often blocked
    )
    for _ in range(6):
        # Because sometimes Groq may temporarily reject requests due to rate limits.
        attempt_start = time.time()
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                data = json.load(response) 
                # convert response(JSON) --> Py DICT
            break
        except urllib.error.HTTPError as error:
            # This is used to catch HTTP error 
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
