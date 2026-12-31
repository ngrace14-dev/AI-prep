"""Pull a fixed number of rows from a Hugging Face dataset via the datasets-server API.
Usage: python3 sample_rows.py <dataset_id> <config> <split> <max_rows> <out.jsonl>
"""
import json, sys, time, urllib.parse, urllib.request

ds, config, split, max_rows, out = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
base = "https://datasets-server.huggingface.co/rows"
offset, written = 0, 0
with open(out, "w", encoding="utf-8") as f:
    while written < max_rows:
        length = min(100, max_rows - written)
        q = urllib.parse.urlencode({"dataset": ds, "config": config, "split": split,
                                    "offset": offset, "length": length})
        with urllib.request.urlopen(f"{base}?{q}", timeout=60) as r:
            data = json.load(r)
        rows = data.get("rows", [])
        if not rows:
            break
        for item in rows:
            row = item["row"]
            # drop embedded image payloads and other bulky binary-ish fields
            row = {k: v for k, v in row.items() if not (isinstance(v, dict) and "src" in v)}
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            written += 1
        offset += len(rows)
        time.sleep(0.2)
print(f"{ds} [{config}/{split}]: wrote {written} rows -> {out}")
