import os
import json
import time
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

MODEL = "gpt-4.1-mini"
PROMPT = "Give me one short friendly greeting sentence."
LOG_PATH = "experiments/case1_variance.jsonl"

def now_iso():
    return datetime.utcnow().isoformat() + "Z"

def log_record(record):
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, default=str) + "\n")

def run_block(label, temperature, runs=5):
    print(f"\n=== {label} | temperature={temperature} ===")
    for i in range(runs):
        t0 = time.time()
        resp = client.responses.create(
            model=MODEL,
            input=PROMPT,
            temperature=temperature,
            max_output_tokens=60,
        )
        latency_ms = int((time.time() - t0) * 1000)
        text = resp.output_text

        print(f"{i+1}. {text}")

        record = {
            "ts": now_iso(),
            "case": "1",
            "label": label,
            "run": i + 1,
            "model": MODEL,
            "prompt": PROMPT,
            "temperature": temperature,
            "max_output_tokens": 60,
            "latency_ms": latency_ms,
            "output_text": text,
            "usage": getattr(resp, "usage", None),
            "response_id": getattr(resp, "id", None),
        }
        log_record(record)

run_block("LOW VARIANCE", 0.0)
run_block("MEDIUM VARIANCE", 0.7)
run_block("HIGH VARIANCE", 1.2)

print(f"\n✅ Wrote logs to: {LOG_PATH}")

