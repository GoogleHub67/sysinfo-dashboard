"""Command-line entry point."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .collectors import collect_system_info
from .dashboard import render_dashboard


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sysinfo",
        description="Display a local Windows or Linux system information dashboard.",
    )
    parser.add_argument(
        "--json",
        metavar="FILE",
        help="also save the collected snapshot as JSON to FILE",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    data = collect_system_info()
    render_dashboard(data)

    if args.json:
        output = Path(args.json).expanduser()
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(data, indent=2), encoding="utf-8")
        from rich import print
        print(f"\\n[green]JSON report saved to[/green] {output.resolve()}")


if __name__ == "__main__":
    main()
