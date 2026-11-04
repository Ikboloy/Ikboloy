"""ChromaCount: reproducible visual counting questions for CV and local VLMs."""
import argparse
import base64
import io
import json
import random
import re
import sys
from pathlib import Path
from urllib.request import Request, urlopen
from PIL import Image, ImageDraw

COLORS = {"red": (210, 55, 55), "blue": (48, 99, 205), "green": (36, 156, 94)}


def scene(seed, touching):
    rng = random.Random(seed)
    image = Image.new("RGB", (180, 100), "white")
    draw = ImageDraw.Draw(image)
    truth = dict.fromkeys(COLORS, 0)
    cells = rng.sample(range(12), rng.randint(2, 9))
    for cell in cells:
        name = rng.choice(list(COLORS))
        x, y = 3 + cell % 6 * 30, 3 + cell // 6 * 49
        draw.ellipse((x, y, x + 14, y + 14), fill=COLORS[name])
        truth[name] += 1
        if touching and cell == cells[0]:
            draw.ellipse((x + 12, y, x + 26, y + 14), fill=COLORS[name])
            truth[name] += 1
    return image, truth


def baseline(image, name):
    # Count four-connected components in an exact RGB mask.
    points = {(i % image.width, i // image.width)
              for i, rgb in enumerate(zip(*[iter(image.convert("RGB").tobytes())] * 3))
              if rgb == COLORS[name]}
    count = 0
    while points:
        stack = [points.pop()]
        count += 1
        while stack:
            x, y = stack.pop()
            for neighbor in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if neighbor in points:
                    points.remove(neighbor)
                    stack.append(neighbor)
    return count


def ask(image, name, model):
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    message = {"role": "user", "content": f"How many {name} disks are visible? Count touching disks separately. Reply with one integer only.",
               "images": [base64.b64encode(buf.getvalue()).decode()]}
    payload = {"model": model, "messages": [message], "stream": False, "options": {"temperature": 0}}
    request = Request("http://127.0.0.1:11434/api/chat", json.dumps(payload).encode(),
                      {"Content-Type": "application/json"})
    with urlopen(request, timeout=120) as response:
        raw = json.load(response)["message"]["content"].strip()
    return (int(raw) if re.fullmatch(r"[0-9]{1,3}", raw) else None), raw


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--scenes", type=int, default=12, help="number of paired scenes")
    p.add_argument("--seed", type=int, default=2026)
    p.add_argument("--model", help="optional installed local Ollama vision model")
    p.add_argument("--output", type=Path, default=Path("run"))
    args = p.parse_args()
    if args.scenes < 1:
        p.error("--scenes must be positive")
    args.output.mkdir(parents=True, exist_ok=True)
    rows = []
    for i in range(args.scenes):
        for split in ("separate", "touching"):
            image, truth = scene(args.seed+i, split == "touching")
            filename = f"{args.seed+i}-{split}.png"
            image.save(args.output / filename)
            for name, expected in truth.items():
                row = dict(image=filename, split=split, color=name, expected=expected,
                           baseline=baseline(image, name))
                if args.model:
                    row["vlm"], row["raw"] = ask(image, name, args.model)
                rows.append(row)
    scores = {}
    for split in ("separate", "touching"):
        subset = [r for r in rows if r["split"] == split]
        scores[split] = {engine: {"correct": sum(r[engine] == r["expected"] for r in subset),
                                  "total": len(subset)} for engine in (["baseline","vlm"] if args.model else ["baseline"])}
    report = dict(seed=args.seed, model=args.model, scores=scores, rows=rows)
    (args.output / "report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(scores, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(f"Run failed; no new report produced: {exc}")
