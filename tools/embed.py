#!/usr/bin/env python3
"""Embed the game sources into a Meridian DomainSpec + seed.

Reads game.html and PLAY.md and writes:
  - defender-spec.json  (the workflow-as-data: fs.write steps)
  - defender-seed.json  (the inputs: the file contents)

Run after editing game.html or PLAY.md so the spec stays in sync.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def read(p: str) -> str:
    return (ROOT / p).read_text(encoding="utf-8")

html = read("game.html")
readme = read("PLAY.md")

spec = {
    "name": "defender-3d",
    "description": "Materialize a playable 3D Defender game (three.js) into build/ via fs.write.",
    "components": {
        "defender.Source": {"html": "string", "readme": "string"},
        "defender.HtmlWritten": {"path": "string", "written": "string"},
        "defender.ReadmeWritten": {"path": "string", "written": "string"},
    },
    "steps": [
        {
            "kind": "emit-effect",
            "name": "write-game",
            "when": ["defender.Source"],
            "effect": "fs.write",
            "args": {"path": "build/index.html", "contents": "{{defender.Source.html}}"},
            "resultCid": "defender.HtmlWritten",
        },
        {
            "kind": "emit-effect",
            "name": "write-readme",
            "when": ["defender.Source"],
            "effect": "fs.write",
            "args": {"path": "build/PLAY.md", "contents": "{{defender.Source.readme}}"},
            "resultCid": "defender.ReadmeWritten",
        },
        {
            "kind": "complete",
            "name": "done",
            "when": ["defender.HtmlWritten", "defender.ReadmeWritten"],
            "result": {"from": "defender.HtmlWritten"},
        },
    ],
}

seed = {"defender.Source": {"html": html, "readme": readme}}

(ROOT / "defender-spec.json").write_text(
    json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
(ROOT / "defender-seed.json").write_text(
    json.dumps(seed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
print(f"wrote defender-spec.json ({len(html):,} chars html) + defender-seed.json")
