import json
from collections import defaultdict

path = "experiments/case1_variance.jsonl"

outputs = defaultdict(set)
counts = defaultdict(int)

with open(path, "r", encoding="utf-8") as f:
    for line in f:
        rec = json.loads(line)
        temp = rec["temperature"]
        text = rec["output_text"]
        outputs[temp].add(text)
        counts[temp] += 1

print("\nCase 1 variance summary:")
for temp in sorted(counts.keys()):
    print(f"- temperature={temp}: {len(outputs[temp])} unique outputs out of {counts[temp]} runs")
