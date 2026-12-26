"""Count faces and, on the benchmark, compute the F-score at 2% with Sandflow's code. Runs in the score-eval image:
score.py /work/runs/<language>/<track> [/work/items]
"""
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import trimesh
from sandflow_evals.metrics.geometry import load_mesh
from sandflow_evals.metrics.rigid import compare

RUNS = Path(sys.argv[1])
ITEMS = Path(sys.argv[2]) if len(sys.argv) > 2 else None


def score(folder):
    execution = json.loads((folder / "execution.json").read_text())
    row = {"id": folder.name, "status": execution["status"], "error": (execution.get("error") or "")[:300], "faces": None, "f_score": 0.0}
    if row["status"] == "OK":
        row["faces"] = len(trimesh.load(folder / "mesh.glb", force="mesh").faces)
        mesh = load_mesh(folder / "mesh.glb")
        if ITEMS and mesh is not None:
            target = load_mesh(ITEMS / folder.name / "target.glb")
            row["f_score"] = float(compare(mesh, target, ("cube24",))["f1_cube24"])
    return row


if __name__ == "__main__":
    rows = []
    with ProcessPoolExecutor(8) as pool:
        for row in pool.map(score, sorted(p.parent for p in RUNS.glob("*/execution.json"))):
            rows.append(row)
            print(row["id"], row["status"], row["faces"], round(row["f_score"], 3), flush=True)
    (RUNS / "scores.json").write_text(json.dumps(rows, indent=1))
