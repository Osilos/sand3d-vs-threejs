"""Recompute what can be recomputed from data/game-objects.json: builds and median faces."""
import json
from pathlib import Path
from statistics import median

objects = json.loads((Path(__file__).parent / "data" / "game-objects.json").read_text())
for language in ("sand3d", "threejs"):
    faces = [o[language]["faces"] for o in objects if o[language]["built"]]
    print(f"{language:8} built {len(faces)}/{len(objects)}  median faces {median(faces):,.0f}  max {max(faces):,}")
