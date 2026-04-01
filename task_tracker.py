from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from enum import Enum
from uuid import uuid4


class Status(str, Enum):
    TODO        = "todo"
    IN_PROGRESS = "in_progress"
    DONE        = "done"


class Priority(str, Enum):
    LOW    = "low"
    MEDIUM = "medium"
    HIGH   = "high"


@dataclass
class Task:
    title:    str
    status:   Status        = Status.TODO
    priority: Priority      = Priority.MEDIUM
    due_date: date | None   = None
    id:       str           = field(default_factory=lambda: str(uuid4()))

    def is_overdue(self) -> bool:
        """Return True if the task is past its due date and not yet done."""
        return (
            self.due_date is not None
            and self.due_date < date.today()
            and self.status is not Status.DONE
        )

    def __str__(self) -> str:
        due = self.due_date.isoformat() if self.due_date else "no due date"
        overdue = " [OVERDUE]" if self.is_overdue() else ""
        return (
            f"[{self.status.value.upper()}] ({self.priority.value}) "
            f"{self.title} — {due}{overdue}"
        )
