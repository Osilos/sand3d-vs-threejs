"""Ask Claude Haiku 5.5 for one program per object: generate.py sand3d|threejs game|benchmark

Uses your AWS credentials and AWS_REGION. An object that already has a program is skipped.
"""
import base64
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from anthropic import AnthropicBedrock

LANGUAGE, TRACK = sys.argv[1:3]
ROOT = Path(__file__).parents[1]
WORK = ROOT / "work"
MODEL = "global.anthropic.claude-haiku-5-5"
PRICE = {"input": 0.10, "cache_read": 0.01, "cache_write": 0.125, "output": 0.50}  # dollars per million tokens
FENCE, PROGRAM = {"sand3d": ("python", "program.py"), "threejs": ("js|javascript", "program.js")}[LANGUAGE]
client = AnthropicBedrock()


def prompt(name):
    return (ROOT / "prompts" / f"{LANGUAGE}-{name}.txt").read_text().removesuffix("\n")


system = prompt("system")
if LANGUAGE == "sand3d":
    docs = {name: (WORK / "docs" / f"{name}.md").read_text() for name in ("api", "guidelines")}
    text = re.sub(r"\{(api|guidelines)\}", lambda m: docs[m[1]], system)
    system = [{"type": "text", "cache_control": {"type": "ephemeral"}, "text": text}]


def content(item):
    if TRACK == "game":
        return [{"type": "text", "text": prompt("game").replace("{prompt}", item["prompt"])}]
    views = [(WORK / "items" / item["id"] / f"view_{angle}.png").read_bytes() for angle in ("045", "135", "225", "315")]
    return [{"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": base64.b64encode(v).decode()}}
            for v in views] + [{"type": "text", "text": prompt("benchmark")}]


def generate(item):
    folder = WORK / "runs" / LANGUAGE / TRACK / item["id"]
    if (folder / "generation.json").exists():
        return
    folder.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    with client.messages.stream(model=MODEL, max_tokens=32000, system=system, output_config={"effort": "medium"},
                                messages=[{"role": "user", "content": content(item)}]) as stream:
        message = stream.get_final_message()
    seconds = round(time.monotonic() - start, 1)
    reply = "".join(block.text for block in message.content if block.type == "text")
    fenced = re.search(rf"```(?:{FENCE})?\n(.*?)```", reply, re.S)
    (folder / PROGRAM).write_text((fenced[1] if fenced else reply).strip() + "\n")
    usage = message.usage
    tokens = {"input": usage.input_tokens, "cache_read": usage.cache_read_input_tokens or 0,
              "cache_write": usage.cache_creation_input_tokens or 0, "output": usage.output_tokens}
    record = {"id": item["id"], "stop_reason": message.stop_reason, "seconds": seconds, "tokens": tokens,
              "cost_usd": sum(tokens[k] * PRICE[k] for k in PRICE) / 1e6}
    (folder / "generation.json").write_text(json.dumps(record))
    print(json.dumps(record), flush=True)


items = json.loads((ROOT / "data" / {"game": "game-objects.json", "benchmark": "benchmark.json"}[TRACK]).read_text())
generate(items[0])  # alone, so that the next calls find the documentation in the cache
with ThreadPoolExecutor(8) as pool:
    list(pool.map(generate, items[1:]))
