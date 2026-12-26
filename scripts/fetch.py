"""Download the sand3d documentation, the 100 Sand3D-Bench objects and the scores Sandflow published, into work/."""
import json
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from huggingface_hub import HfFileSystem, hf_hub_download

WORK = Path(__file__).parents[1] / "work"
DOCS = "https://raw.githubusercontent.com/Sandflow-ai/sand3d/v1.7.0/docs/"
BENCH = "datasets/Sandflow/sand3d-bench@76d1c97d538b2dd71578c91c437a34063cc09e26"

(WORK / "docs").mkdir(parents=True, exist_ok=True)
for name in ("api.md", "guidelines.md"):
    urllib.request.urlretrieve(DOCS + name, WORK / "docs" / name)

published = pd.read_parquet(hf_hub_download("Sandflow/sandflow-evals-results", "sand3d-bench-orbit/test.parquet",
                                            repo_type="dataset", revision="v1", local_dir=WORK / "published"))
items = published.drop_duplicates("item_id")[["item_id", "category_group"]].sort_values("item_id")
rng = np.random.default_rng(0)
wanted = set()
for group in ("organic", "hard-surface"):
    wanted.update(rng.choice(items[items.category_group == group].item_id.tolist(), 50, replace=False).tolist())
drawn = {o["id"] for o in json.loads((WORK.parent / "data" / "benchmark.json").read_text())}
assert wanted == drawn, "the draw differs from the objects in data/benchmark.json"

fs, found = HfFileSystem(), 0
for path in sorted(fs.glob(f"{BENCH}/data/*.parquet")):
    with fs.open(path, "rb") as stream:
        file = pq.ParquetFile(stream)
        column = file.metadata.schema.names.index("item_id")
        for group in range(file.metadata.num_row_groups):
            stats = file.metadata.row_group(group).column(column).statistics
            if stats is not None and stats.has_min_max and not any(stats.min <= i <= stats.max for i in wanted):
                continue
            for row in file.read_row_group(group).to_pylist():
                if row["item_id"] not in wanted:
                    continue
                folder = WORK / "items" / row["item_id"]
                folder.mkdir(parents=True, exist_ok=True)
                for angle in ("045", "135", "225", "315"):
                    (folder / f"view_{angle}.png").write_bytes(row[f"view_{angle}"]["bytes"])
                (folder / "target.glb").write_bytes(row["target_glb"])
                found += 1
print("fetched", found, "of", len(wanted))
