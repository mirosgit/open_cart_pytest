from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import List


@dataclass
class TraceEntry:
    timestamp: str
    message: str


class ActionTracer:

    def __init__(self) -> None:
        self._entries: List[TraceEntry] = []

    def add_step(self, message: str) -> None:
        timestamp = datetime.now(timezone.utc).isoformat()
        self._entries.append(TraceEntry(timestamp=timestamp, message=message))

    def to_json(self) -> str:
        return json.dumps([asdict(entry) for entry in self._entries], indent=2)

    def __len__(self) -> int:
        return len(self._entries)
