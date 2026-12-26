"""Put data/benchmark.json next to the scores Sandflow published for the same 100 objects. Run fetch.py first."""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parents[1]
bench = json.loads((ROOT / "data" / "benchmark.json").read_text())
published = pd.read_parquet(ROOT / "work" / "published" / "sand3d-bench-orbit" / "test.parquet")
published = published[published.item_id.isin([o["id"] for o in bench])]
rows = [published[["system", "language", "item_id", "category_group", "executed", "f1_rigid"]]]
for key, language in (("sand3d", "sand3d"), ("threejs", "three.js")):
    rows.append(pd.DataFrame([{"system": "Claude Haiku 5.5 (this repo)", "language": language, "item_id": o["id"],
                               "category_group": {"manufactured": "hard-surface"}.get(o["category"], o["category"]),
                               "executed": o[key]["built"], "f1_rigid": o[key]["f_score"]} for o in bench]))
table = pd.concat(rows).astype({"executed": float})
systems = table.groupby(["system", "language"])
result = systems.agg(objects=("item_id", "count"), built=("executed", "mean"), f_score=("f1_rigid", "mean"))
for group in ("hard-surface", "organic"):
    result[group] = table[table.category_group == group].groupby(["system", "language"]).f1_rigid.mean()
print(result.sort_values("f_score", ascending=False).round(3).to_string())
