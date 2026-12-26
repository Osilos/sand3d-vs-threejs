"""Recompute the figures of the README from data/game-objects.json and data/benchmark.json."""
import json
import random
from pathlib import Path
from statistics import mean, median

DATA = Path(__file__).parent / "data"
LANGUAGES = ("sand3d", "threejs")


def interval(gaps, draws=20_000):
    """95% confidence interval of the mean, by bootstrap."""
    rng = random.Random(0)
    means = sorted(mean(rng.choices(gaps, k=len(gaps))) for _ in range(draws))
    return means[draws // 40], means[-draws // 40]


def writing(rows, language):
    runs = [row[language] for row in rows]
    return (f"median {median(r['seconds'] for r in runs):.1f} s, {median(r['output_tokens'] for r in runs):,.0f} tokens, "
            f"mean ${mean(r['cost_usd'] for r in runs):.4f}, total ${sum(r['cost_usd'] for r in runs):.3f}")


def gap_line(name, rows):
    gaps = [row["threejs"]["f_score"] - row["sand3d"]["f_score"] for row in rows]
    low, high = interval(gaps)
    print(f"  {name}: three.js - sand3d = {mean(gaps):+.3f}, 95% interval {low:+.3f} to {high:+.3f}")


game = json.loads((DATA / "game-objects.json").read_text())
bench = json.loads((DATA / "benchmark.json").read_text())

print(f"{len(game)} game objects")
for language in LANGUAGES:
    faces = [o[language]["faces"] for o in game if o[language]["built"]]
    print(f"  {language:8} built {len(faces)}/{len(game)}, {writing(game, language)}, median faces {median(faces):,.0f}")

print(f"Sand3D-Bench, {len(bench)} objects")
for language in LANGUAGES:
    print(f"  {language:8} {writing(bench, language)}")
    for category in ("manufactured", "organic", "all"):
        runs = [o[language] for o in bench if category in ("all", o["category"])]
        built = [r["f_score"] for r in runs if r["built"]]
        print(f"    {category:12} built {len(built)}/{len(runs)}, F-score {mean(r['f_score'] for r in runs):.3f}, built only {mean(built):.3f}")
gap_line("all objects", bench)
both = [o for o in bench if o["sand3d"]["built"] and o["threejs"]["built"]]
gap_line(f"{len(both)} objects built in both", both)
gaps = [round(o["threejs"]["f_score"] - o["sand3d"]["f_score"], 3) for o in bench]
print(f"  three.js higher on {sum(g > 0.02 for g in gaps)}, sand3d on {sum(g < -0.02 for g in gaps)}, ties {sum(abs(g) <= 0.02 for g in gaps)}")
