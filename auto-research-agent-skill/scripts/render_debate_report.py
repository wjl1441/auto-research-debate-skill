#!/usr/bin/env python3
"""Create a deterministic markdown skeleton for a multi-round debate report.

This script is intentionally model-agnostic. It does not call any LLM API.
An LLM agent can use the generated file as a structured draft and fill the sections.
"""

from __future__ import annotations

import argparse
from pathlib import Path


def build_report(topic: str, rounds: int) -> str:
    lines: list[str] = []
    lines.append(f"# Multi-Round Debate Report: {topic}")
    lines.append("")
    lines.append("## Configuration")
    lines.append("")
    lines.append(f"- Topic: {topic}")
    lines.append(f"- Rounds: {rounds}")
    lines.append("- Agents: Pro, Con, Judge")
    lines.append("")

    for round_id in range(1, rounds + 1):
        lines.append(f"## Round {round_id}")
        lines.append("")
        lines.append("### Pro")
        lines.append(f"[Pro Agent argument for round {round_id}]")
        lines.append("")
        lines.append("### Con")
        lines.append(f"[Con Agent counterargument for round {round_id}]")
        lines.append("")

    lines.append("## Final Judge Synthesis")
    lines.append("")
    lines.append("### Key insights")
    lines.append("[Key insights]")
    lines.append("")
    lines.append("### Strongest Pro arguments")
    lines.append("[Strongest Pro arguments]")
    lines.append("")
    lines.append("### Strongest Con arguments")
    lines.append("[Strongest Con arguments]")
    lines.append("")
    lines.append("### Unresolved uncertainties")
    lines.append("[Unresolved uncertainties]")
    lines.append("")
    lines.append("### Future research directions")
    lines.append("[Future research directions]")
    lines.append("")
    lines.append("### Final judgment")
    lines.append("[Balanced conclusion]")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a multi-round debate report skeleton.")
    parser.add_argument("--topic", required=True, help="Debate topic")
    parser.add_argument("--rounds", type=int, default=3, help="Number of debate rounds")
    parser.add_argument("--output", default="outputs/debate_report.md", help="Output markdown path")
    args = parser.parse_args()

    if args.rounds < 1:
        raise ValueError("--rounds must be at least 1")

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(build_report(args.topic, args.rounds), encoding="utf-8")
    print(f"wrote {output_path}")


if __name__ == "__main__":
    main()
