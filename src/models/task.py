
""" Task data model."""

from dataclasses import dataclass

@dataclass

class Task:
    """
    Represents a single task.

    Attributes:
        id: Unique task identifier
        title: Task description
        done: Task completion status (False = pending, True = completed)

    Example:
        >>> task = Task(id=1, title="Buy milk", done=False)
        >>> print(task.title)
        Buy milk
        >>> print(task.done)
        False
    """
    id: int
    title: str
    done: bool

    def to_dict(self) -> dict:
        """
        Convert task to dictionary for CSV serialization.

        Returns:
            Dictionary with task data
        """
        return {
            "id": self.id,
            "title": self.title,
            "done": self.done,
        }
