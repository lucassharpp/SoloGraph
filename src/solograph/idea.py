"""Idea model helpers for SoloGraph Idea Loom."""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, List, Optional


def _now_iso() -> str:
    return datetime.utcnow().isoformat() + "Z"


@dataclass
class IdeaAction:
    label: str
    due_on: Optional[str] = None
    done: bool = False

    def to_dict(self) -> Dict[str, Any]:
        return {
            "label": self.label,
            "due_on": self.due_on,
            "done": self.done,
        }


@dataclass
class Idea:
    title: str
    area: str
    description: str = ""
    tags: List[str] = field(default_factory=list)
    actions: List[IdeaAction] = field(default_factory=list)
    created_at: str = field(default_factory=_now_iso)
    status: str = "spark"

    def add_tag(self, tag: str) -> None:
        if tag not in self.tags:
            self.tags.append(tag)

    def add_action(self, action: IdeaAction) -> None:
        self.actions.append(action)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "area": self.area,
            "description": self.description,
            "tags": list(self.tags),
            "actions": [act.to_dict() for act in self.actions],
            "created_at": self.created_at,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, payload: Dict[str, Any]) -> "Idea":
        actions = [
            IdeaAction(
                label=act.get("label", "Untitled"),
                due_on=act.get("due_on"),
                done=act.get("done", False),
            )
            for act in payload.get("actions", [])
        ]
        instance = cls(
            title=payload.get("title", "Untitled idea"),
            area=payload.get("area", "misc"),
            description=payload.get("description", ""),
            tags=payload.get("tags", []),
            actions=actions,
            created_at=payload.get("created_at", _now_iso()),
            status=payload.get("status", "spark"),
        )
        return instance
