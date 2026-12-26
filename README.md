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
| Tokens generated, median | 6,200 | 3,400 |
| Program size, median | 1.6 KB | 3.2 KB |
| Documentation in the prompt | 26,000 tokens | none |

All 30 objects side by side, with the time and cost of each: [GALLERY.md](GALLERY.md).

**Sand3D-Bench**, 100 of its 600 objects (50 manufactured, 50 plants or rocks). The model sees four views and writes the program that rebuilds the shape. Scored with Sandflow's own code, [sandflow-evals](https://github.com/Sandflow-ai/sandflow-evals):

| | sand3d | three.js |
|---|---:|---:|
| Programs that build | 92 / 100 | 99 / 100 |
| F-score at 2%, failed build = 0 | 0.515 | 0.567 |
| F-score, built objects only | 0.560 | 0.572 |
| Faces per object, median | 5,049 | 2,668 |
| Writing time, median | 20 s | 15 s |
| Cost per object, mean | $0.0026 | $0.0019 |
| Tokens generated, median | 3,900 | 3,200 |

The gap is 0.051 (95% confidence interval: 0.010 to 0.094). About two thirds of it comes from programs that don't build. On the 91 objects built in both languages, it falls to 0.020, and that could be chance (-0.016 to 0.054).

three.js scores higher on 55 objects, sand3d on 33, and 12 are ties. The scores of the 100 objects, the results by kind of object and the error of each failed program: [BENCHMARK.md](BENCHMARK.md).

![Scores on Sand3D-Bench](images/sand3d-3-benchmark.png)

I ran only the two Haiku lines. The other scores are published by Sandflow, on the same 100 objects. Sandflow ran the frontier models at minimal reasoning, and Haiku ran at medium effort here, so compare those lines with care.

## How I measured

- **Model:** Claude Haiku 5.5 on Amazon Bedrock, medium effort, one request per object, eight at a time, on 17 December 2026.
- **Prompts:** the full text is in [prompts/](prompts). sand3d gets its API reference and its guidelines (v1.7.0). three.js gets a few rules and no documentation.
- **Time:** from sending the request to the end of the answer.
- **Cost:** $0.10 per million tokens read and $0.50 per million generated. The sand3d documentation comes from the prompt cache, at a tenth of the price. Without the cache, each sand3d object would cost $0.0023 more.
- **Build:** each program runs in its own container, without network.
- **Score:** Sandflow's code scales both shapes to the same size, aligns them, then checks how much of the two surfaces lies within 2% of each other. Colors and real size don't count.

## Limits

- One try per object. 7 of the 8 sand3d failures on the benchmark give a clear error that a second try would probably fix.
- 30 objects judged by eye is a small sample.
- The benchmark measures how well a model copies a shape it sees, not how good a game object is.
- One model tested. Dust, which is trained on sand3d, scores well above Haiku.

## What's in this repo

- `data/game-objects.json`: the 30 prompts and, for each language, whether the object built, its faces, time, tokens and cost
- `data/benchmark.json`: the same for the 100 benchmark objects, with their score instead of their faces
- `data/results.json`: every aggregate figure above
- `summary.py`: recomputes these figures from the two data files (`python3 summary.py`, nothing to install)
- `prompts/`: the full prompts
- `scripts/`: everything needed to run it again, for about $0.60 of tokens ([how to](scripts/README.md))
- `renders/`: the 59 renders (three.js r187)
- `examples/`: the only program I still have, in sand3d. Built and scored again with these scripts, it gets the same 0.403 as in the table

Not included: the programs Haiku wrote and their meshes, except that one, because I didn't keep them. So the program sizes and the faces on the benchmark can be read here but not recomputed. Scores are stored with three decimals, so a recomputed average can differ by 0.001.

## Credits

This work builds on what [Sandflow](https://sandflow.ai) published:

- [sand3d](https://github.com/Sandflow-ai/sand3d), the language, and [sandflow-evals](https://github.com/Sandflow-ai/sandflow-evals), the scoring code: Apache 2.0
- [Sand3D-Bench](https://huggingface.co/datasets/Sandflow/sand3d-bench), the benchmark: CC BY 4.0. None of its images or models are copied here.
- *Dust: Small Open Models That Write 3D Assets as Code*, Neveu et al., 2026, [arXiv:2612.20963](https://arxiv.org/abs/2612.20963)

[three.js](https://threejs.org) is under the MIT license.
