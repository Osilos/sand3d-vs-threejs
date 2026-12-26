"""Run every program in its own container, without network: build.py sand3d|threejs game|benchmark

BUILD_SECONDS and BUILD_MEMORY raise the limits of the sand3d builds (240 and 3g by default).
"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

LANGUAGE, TRACK = sys.argv[1:3]
RUNS = Path(__file__).resolve().parents[1] / "work" / "runs" / LANGUAGE / TRACK
if LANGUAGE == "sand3d":
    PROGRAM, SECONDS, WORKERS = "program.py", os.environ.get("BUILD_SECONDS", "240"), 6
    LIMITS = ["--platform", "linux/amd64", "--tmpfs", "/tmp:rw,size=2g", "--memory", os.environ.get("BUILD_MEMORY", "3g"), "--pids-limit", "512"]
    COMMAND = ["sand3d-eval", "timeout", SECONDS, "python", "-m", "sandflow_evals.execute.sand3d_worker",
               "program.py", "mesh.glb", "execution.json", "strict", "parts"]
else:
    PROGRAM, SECONDS, WORKERS = "program.js", "60", 8
    LIMITS = ["--tmpfs", "/tmp:rw,size=256m", "--memory", "2g", "--pids-limit", "128"]
    COMMAND = ["threejs-eval", "timeout", SECONDS, "node", "/app/build.mjs"]


def build(folder):
    result = folder / "execution.json"
    if not result.exists():
        run = subprocess.run(["docker", "run", "--rm", "--network", "none", "--read-only", "--cpus", "1", "--cap-drop", "ALL",
                              "--security-opt", "no-new-privileges", "-e", "HOME=/tmp", *LIMITS, "-v", f"{folder}:/work", "-w", "/work", *COMMAND],
                             capture_output=True, text=True, errors="replace", timeout=int(SECONDS) + 120)
        if run.returncode == 125:  # Docker itself failed: say nothing about the program
            raise SystemExit(run.stderr)
        if not result.exists():
            status = {124: "ERR_TIMEOUT", 137: "ERR_OOM"}.get(run.returncode, "ERR_EXEC")
            result.write_text(json.dumps({"status": status, "error": (run.stderr or run.stdout)[-1500:]}))
    print(folder.name, json.loads(result.read_text())["status"], flush=True)


with ThreadPoolExecutor(WORKERS) as pool:
    list(pool.map(build, sorted(p.parent for p in RUNS.glob(f"*/{PROGRAM}"))))
