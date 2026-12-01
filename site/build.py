#!/usr/bin/env python3
"""Build the offline page or bind the same content to an unpublished Yukon page."""
import argparse
import base64
import json
import re
import sys
import uuid
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PAPER = "https://raw.githubusercontent.com/anthropics/formal-math/487d55985d80f85f6b749248c513ec43eae38336/lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf"
TITLE = "Quantum Lattice Proof Golf"
DESCRIPTION = (
    "Shorten the proof of Theorem 1.1 and Corollary 1.5 in Galactic quasi-polynomial "
    "quantum algorithms for integral and module lattices. Both targets and their "
    "resource and probability guarantees must follow from the revised proof DAG."
)


def artwork(filename):
    return "data:image/svg+xml;base64," + base64.b64encode((HERE / filename).read_bytes()).decode("ascii")


def embedded(value):
    # A literal closing tag in a theorem must remain text inside its JSON element.
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def page_import(args, lines):
    for value, name in [(args.artwork_url, "--artwork-url"), (args.repository_url, "--repository-url")]:
        if not value or urlsplit(value).scheme != "https" or not urlsplit(value).netloc:
            raise ValueError(f"{name} must be a real HTTPS URL")
    uuid.UUID(args.benchmark_id)
    if not args.benchmark_ref:
        raise ValueError("--benchmark-ref is required with --page-import")
    return {
        "benchmarkId": args.benchmark_id, "published": False,
        "presentation": {
            "version": 1,
            "identity": {"slug": "quantum-lattice-proof-golf", "title": TITLE,
                         "category": "Mathematics", "description": DESCRIPTION},
            "artwork": {"src": args.artwork_url, "alt": "Three highlighted unit axes in a cubic lattice."},
            "credits": {"status": "provided", "text": "Based on Anthropic’s Galactic quasi-polynomial quantum algorithms for integral and module lattices (November 2026). The proof-golf format builds on Yukon’s Proof Golf: Kakeya."},
            "howItWorks": {"body": "Choose a verified parent or the seed. Supply complete replacement proof blocks and their dependencies. The structural gate reconstructs and scores the proof DAG. Mathematical reviewers check the changed reasoning, affected uses and locked targets. Independent review determines eligibility for ranking."},
            "problemFormulation": {"body": DESCRIPTION + "\n\nTheorem 1.1 asks for an orthonormal basis of a promised rotation of the cubic lattice. Corollary 1.5 constructs a two-stage sampler on the dual of an integral lattice. Lower verified line counts rank higher."},
            "rules": {"objective": DESCRIPTION, "submission": "Edit submission/entry.json and use the packer to generate the canonical state and review packet.",
                      "evaluation": "A candidate must save at least 12 normalized print lines from its parent and pass the mathematical DAG verifier.",
                      "limitations": "The full mathematical proof and its downstream uses count. Preserve both target statements and all their conditions."},
            "participation": {"benchmarkRef": args.benchmark_ref, "repositoryUrl": args.repository_url,
                              "prerequisites": "Python 3 and the Yukon CLI for hosted participation.",
                              "cloneCommand": "yukon clone " + args.benchmark_ref + " quantum-lattice-proof-golf",
                              "setupCommand": "cd quantum-lattice-proof-golf",
                              "runCommand": "python3 tools/pack.py && python3 tools/pack.py --check",
                              "editScope": "Edit submission/entry.json. Regenerate the derived packet with tools/pack.py.",
                              "submitCommand": "yukon submit"},
            "results": {"kind": "pareto", "metricName": "Normalized print lines", "unit": "lines", "direction": "-", "precision": 0,
                        "description": f"The reference proof costs {lines} normalized lines. Lower verified scores rank higher.",
                        "progressDescription": "Shortest accepted proof over time, in normalized print lines.",
                        "defaultView": {"mode": "record", "objective": "lines"},
                        "objectives": [{"name": "lines", "label": "Normalized print lines", "direction": "-", "unit": "lines", "precision": 0}]},
            "links": {"help": args.repository_url, "terms": "/terms", "privacy": "/privacy"},
        }
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--course", type=Path, default=ROOT / "checkers" / "course.json")
    parser.add_argument("--metrics", type=Path, default=ROOT / "submission" / "metrics.json")
    parser.add_argument("--output", type=Path, default=Path("quantum-lattice-proof-golf.html"))
    parser.add_argument("--in-kit", action="store_true", help="Build site/index.html with links to the extracted source files")
    parser.add_argument("--page-import", type=Path)
    parser.add_argument("--benchmark-id")
    parser.add_argument("--benchmark-ref")
    parser.add_argument("--repository-url")
    parser.add_argument("--artwork-url")
    args = parser.parse_args()
    course = json.loads(args.course.read_text())
    metrics = json.loads(args.metrics.read_text())
    lines = metrics["lines"]
    if type(lines) is not int or lines < 0:
        raise ValueError("Seed line count must be an integer")
    sys.path.insert(0, str(ROOT / "checkers"))
    from lattice_gate import base_nodes, score, walk
    nodes = course["nodes"]
    base = base_nodes(course)
    route = walk(base, course["targets"])
    if score(base, route, course) != lines or metrics.get("depth") != 0:
        raise ValueError("Score and course disagree. Regenerate the reference pack before building the page.")
    wanted = ("title", "statement", "proof", "deps", "pages")
    public = {id_: {k: n.get(k, "") if k == "pages" else n[k] for k in wanted}
              for id_, n in nodes.items()}
    for id_, n in public.items():
        original = nodes[id_]
        n["fixed"] = bool(original.get("fixed"))
        n["lines"] = score(base, [id_], course) if id_ in route else 0
        locator = original.get("proof_locator") or {}
        if isinstance(locator, list):
            locator = locator[0] if locator else {}
        n["proof_page"] = locator.get("first_page")
        if not isinstance(n["title"], str) or not isinstance(n["statement"], str):
            raise ValueError(f"Invalid seed title/statement for {id_}")
        if not isinstance(n["proof"], list) or not all(isinstance(x, str) for x in n["proof"]):
            raise ValueError(f"Invalid seed proof for {id_}")
        if any(d not in nodes for d in n["deps"]):
            raise ValueError(f"Missing dependency for {id_}")
    if len(course["targets"]) != 2 or any(id_ not in nodes for id_ in course["targets"]):
        raise ValueError("Expected both protected targets")
    replacements = {
        "__PAPER__": "../source/paper.pdf" if args.in_kit else PAPER,
        "__KITMODE__": "true" if args.in_kit else "false",
        "__KITLINK__": "../submission/entry.json" if args.in_kit else "quantum-lattice-proof-golf.zip",
        "__KITACTION__": "Open entry template ↗" if args.in_kit else "Download challenge kit ↓", "__LOGO__": artwork("yukon-logo.svg"), "__ART__": artwork("lattice.svg"),
        "__COURSE__": embedded({"targets": course["targets"], "nodes": public}),
        "__LINES__": f"{lines:,}", "__NODES__": f"{len(nodes):,}",
    }
    html = re.sub(r"__(?:PAPER|LOGO|ART|COURSE|LINES|NODES|KITMODE|KITLINK|KITACTION)__", lambda m: replacements[m.group(0)], (HERE / "template.html").read_text())
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(html)
    if args.page_import:
        if not args.benchmark_id:
            parser.error("Supply the live --benchmark-id for --page-import")
        args.page_import.write_text(json.dumps(page_import(args, lines), ensure_ascii=False, indent=2) + "\n")
    print(f"Built {args.output} with {len(nodes)} seed nodes and {lines} lines.")


if __name__ == "__main__":
    main()
