import json
import random
from pathlib import Path


class CalloutStore:
    """JSON-backed map of member id -> list of call-out lines.

    Keys are stringified user IDs (JSON objects can't have int keys).
    Lines are stored raw ("get off Twitter, sweetie"); lines.callout()
    prefixes the mention at delivery time.
    """

    def __init__(self, path: Path):
        self.path = path
        self.callouts: dict[str, list[str]] = {}
        self.load()

    def load(self) -> None:
        if self.path.exists():
            self.callouts = json.loads(self.path.read_text(encoding="utf-8"))

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps(self.callouts, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    def add(self, user_id: int, line: str) -> None:
        self.callouts.setdefault(str(user_id), []).append(line)
        self.save()

    def remove(self, user_id: int) -> bool:
        """Drop all lines for a member. Returns False if they had none."""
        if str(user_id) not in self.callouts:
            return False
        del self.callouts[str(user_id)]
        self.save()
        return True

    def lines_for(self, user_id: int) -> list[str]:
        return self.callouts.get(str(user_id), [])

    def all_ids(self) -> list[int]:
        return [int(uid) for uid in self.callouts]

    def random_callout(self) -> tuple[int, str] | None:
        """A (user_id, line) pair chosen uniformly across all lines."""
        pairs = [
            (int(uid), line)
            for uid, user_lines in self.callouts.items()
            for line in user_lines
        ]
        if not pairs:
            return None
        return random.choice(pairs)
