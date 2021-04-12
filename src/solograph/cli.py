"""Minimal CLI to power SoloGraph Idea Loom."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

from .idea import Idea, IdeaAction
from .store import SoloGraphStore


def _parse_tags(raw: str | None) -> list[str]:
    if not raw:
        return []
    return [segment.strip() for segment in raw.split(",") if segment.strip()]


def _render(ideas: Iterable[Idea]) -> None:
    for idx, idea in enumerate(ideas, start=1):
        tags = ", ".join(idea.tags) or "no tags"
        actions = len(idea.actions)
        print(
            f"[{idx}] {idea.title} ({idea.area}) · {idea.status} · {tags} · {actions} action(s)"
        )


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="SoloGraph Idea Loom keeps a personal ledger of solo project sparks."
    )
    parser.add_argument(
        "--data-path",
        default="data/ideas.json",
        help="Path to the JSON journal file.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Record a fresh spark.")
    add_parser.add_argument("title", help="Short title for the idea.")
    add_parser.add_argument("area", help="Area (tool, web3, learn, etc.).")
    add_parser.add_argument(
        "--description", "-d", default="", help="Add a quick description."
    )
    add_parser.add_argument(
        "--tags", "-t", help="Comma separated tags for later filtering."
    )
    add_parser.add_argument(
        "--action",
        "-a",
        action="append",
        help="Optional action note. Repeat to capture a few.",
    )
    add_parser.add_argument(
        "--status",
        "-s",
        default="spark",
        choices=["spark", "building", "paused"],
        help="Status to show for the idea.",
    )

    list_parser = subparsers.add_parser("list", help="Show the saved sparks.")
    list_parser.add_argument(
        "--area", "-A", help="Filter to a single area."
    )
    list_parser.add_argument(
        "--status", "-S", help="Show only items with this status."
    )

    args = parser.parse_args(argv)
    store = SoloGraphStore(Path(args.data_path))

    if args.command == "add":
        idea = Idea(title=args.title, area=args.area, description=args.description)
        idea.tags.extend(_parse_tags(args.tags))
        idea.status = args.status
        for action in args.action or []:
            idea.add_action(IdeaAction(label=action))
        store.append(idea)
        print(f"Captured idea '{idea.title}' in area '{idea.area}'.")
    elif args.command == "list":
        ideas = store.read()
        if args.area:
            ideas = [item for item in ideas if item.area == args.area]
        if args.status:
            ideas = [item for item in ideas if item.status == args.status]
        if not ideas:
            print("No sparks logged yet.")
            return
        _render(ideas)
