# sand3d vs three.js: which one does an LLM write better?

[sand3d](https://github.com/Sandflow-ai/sand3d) is a language Sandflow designed so that LLMs can describe 3D objects. I gave the same model, Claude Haiku 5.5, the same objects to write in sand3d and directly in three.js.

![Six objects written by Haiku 5.5, in sand3d on top and in three.js below](images/sand3d-1-cover.png)

## Results

**30 game objects**, one short sentence each ("wooden kitchen chair"), medium effort, one try:

| | sand3d | three.js |
|---|---:|---:|
| Objects that build | 29 / 30 | 30 / 30 |
| Writing time, median | 29 s | 15 s |
| Cost per object, mean | $0.0036 | $0.0021 |
| Tokens generated, median | 5,900 | 3,400 |
| Program size, median | 1.6 KB | 3.2 KB |
| Documentation in the prompt | 26,000 tokens | none |

All 30 objects side by side: [GALLERY.md](GALLERY.md).

**Sand3D-Bench**, 100 of its 600 objects (50 manufactured, 50 plants or rocks). The model sees four views and writes the program that rebuilds the shape. Scored with Sandflow's own code, [sandflow-evals](https://github.com/Sandflow-ai/sandflow-evals):

| | sand3d | three.js |
|---|---:|---:|
| Programs that build | 92 / 100 | 99 / 100 |
| F-score at 2%, failed build = 0 | 0.515 | 0.567 |
| F-score, built objects only | 0.560 | 0.572 |
| Faces per object, median | 5,049 | 2,668 |

The gap is 0.051 (95% confidence interval: 0.010 to 0.094). Most of it comes from programs that don't build.

![Scores on Sand3D-Bench](images/sand3d-3-benchmark.png)

I ran only the two Haiku lines. The other scores are published by Sandflow, on the same 100 objects. Sandflow ran the frontier models at minimal reasoning, and Haiku ran at medium effort here, so compare those lines with care.

## Limits

- One try per object. 7 of the 8 sand3d failures on the benchmark give a clear error that a second try would probably fix.
- 30 objects judged by eye is a small sample.
- The benchmark measures how well a model copies a shape it sees, not how good a game object is.
- One model tested. Dust, which is trained on sand3d, scores well above Haiku.

## What's in this repo

- `data/game-objects.json`: the 30 prompts, whether each object built, and its number of faces
- `data/results.json`: every aggregate figure above
- `renders/`: the 59 renders (three.js r187)
- `summary.py`: recomputes builds and median faces from the data (`python summary.py`)

Not included yet: the full prompts, the programs Haiku wrote, the per-object times, costs and scores, and the scripts. Until they are, the other figures can be read here but not recomputed.

## Credits

This work builds on what [Sandflow](https://sandflow.ai) published:

- [sand3d](https://github.com/Sandflow-ai/sand3d), the language, and [sandflow-evals](https://github.com/Sandflow-ai/sandflow-evals), the scoring code: Apache 2.0
- [Sand3D-Bench](https://huggingface.co/datasets/Sandflow/sand3d-bench), the benchmark: CC BY 4.0. None of its images or models are copied here.
- *Dust: Small Open Models That Write 3D Assets as Code*, Neveu et al., 2026, [arXiv:2612.20963](https://arxiv.org/abs/2612.20963)

[three.js](https://threejs.org) is under the MIT license.
