# Run it again

These are cleaned versions of the scripts I ran: same requests, same limits, same scoring code. A new run gives new programs, so expect slightly different figures.

You need Docker, [uv](https://docs.astral.sh/uv/) and an AWS account with access to Claude Haiku 5.5 on Bedrock. The 260 programs cost about $0.60. I ran this on a Mac only. Everything is written to `work/`, which git ignores.

Run the commands from the root of the repo.

**1. Download** the sand3d documentation, the 100 benchmark objects and the scores Sandflow published:

```bash
uv run --with numpy --with pandas --with pyarrow --with huggingface_hub python scripts/fetch.py
```

**2. Write** the programs. This is the step that costs money:

```bash
export AWS_REGION=us-east-1
for language in sand3d threejs; do for track in game benchmark; do
  uv run --with 'anthropic[bedrock]' python scripts/generate.py $language $track
done; done
```

**3. Build** the programs, each in its own container without network. The sand3d image contains Blender and takes a while to make:

```bash
docker build --platform linux/amd64 -t sand3d-eval -f scripts/docker/sand3d.Dockerfile scripts/docker
docker build -t threejs-eval scripts/docker/threejs
for language in sand3d threejs; do for track in game benchmark; do
  python3 scripts/build.py $language $track
done; done
```

If a sand3d program ends in `ERR_TIMEOUT` or `ERR_OOM`, delete its `execution.json` and run its build again with `BUILD_SECONDS=600 BUILD_MEMORY=6g`. I did this for three programs.

**4. Score** them. The game objects have no target shape, so only their faces are counted:

```bash
docker build -t score-eval -f scripts/docker/score.Dockerfile scripts/docker
score() { docker run --rm --network none -e HOME=/tmp -v "$PWD/scripts:/scripts:ro" -v "$PWD/work:/work" score-eval python /scripts/score.py "$@"; }
for language in sand3d threejs; do
  score /work/runs/$language/game
  score /work/runs/$language/benchmark /work/items
done
```

**5. Look at the results.** `python3 -m http.server`, then open http://localhost:8000/scripts/render.html to see the 30 game objects side by side. This is the page that made the images in `renders/`.

To compare my scores with every model Sandflow published, on the same 100 objects:

```bash
uv run --with pandas --with pyarrow python scripts/compare.py
```
