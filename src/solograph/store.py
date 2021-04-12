"""Persistence helpers for SoloGraph Idea Loom."""

import json
from pathlib import Path
from typing import List

from .idea import Idea


class SoloGraphStore:
    """A tiny JSON-backed store that keeps idea history."""

    def __init__(self, path: Path | str = "data/ideas.json"):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("[]", encoding="utf-8")

    def read(self) -> List[Idea]:
        raw = json.loads(self.path.read_text(encoding="utf-8"))
        return [Idea.from_dict(entry) for entry in raw]

    def write(self, ideas: List[Idea]) -> None:
        payload = [idea.to_dict() for idea in ideas]
        self.path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def append(self, idea: Idea) -> None:
        ideas = self.read()
        ideas.append(idea)
        self.write(ideas)
