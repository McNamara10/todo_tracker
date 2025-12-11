"""CSV storage layer for task."""

import csv
from typing import List, Optional
import os
from pathlib import Path

from src.models.task import Task


class TaskStorage:
    """
    Manage task persistence in CSV format.

    Provides CRUD operations for tasks stored in a CSV file.
    Supports context manager protocol for safe resource handling.

    Args:
        filepath: Path to the CSV file for storage
    """

    def __init__(self, filepath: str):
        """
        Initialize storage with file path.

        Args:
            filepath: Path to CSV file
        """
        self.filepath = filepath
        self._file_handle: Optional[object] = None
        self._fieldnames = ['id', 'title', 'done']

    def __enter__(self) -> "TaskStorage":
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """Context manager exit - ensures file is closed."""
        self.close()

    def close(self) -> None:
        """
        Close the file handle if open.

        Note: Current implementation uses context managers for file operations,
        so this method is mainly for compatibility with the original interface.
        """
        if self._file_handle:
            try:
                self._file_handle.close()
            except Exception:
                pass  # Already closed or error
            finally:
                self._file_handle = None

    def __repr__(self) -> str:
        """String representation for debugging."""
        return f"TaskStorage(filepath='{self.filepath}')"

    def initialize(self) -> None:
        """
        Create CSV file with headers if it doesn't exist.

        Creates parent directory if needed. Writes CSV header
        if file doesn't exist or is empty.

        Raises:
            IOError: If file cannot be created or written to
            PermissionError: If lacking permissions to create file/directory
        """
        # Create directory if it doesn't exist
        directory = os.path.dirname(self.filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)

        # Check if file needs initialization
        needs_header = False

        if not os.path.exists(self.filepath):
            needs_header = True
        elif os.path.getsize(self.filepath) == 0:
            needs_header = True

        # Write header if needed
        if needs_header:
            try:
                with open(self.filepath, "w", newline="", encoding="utf-8") as f:
                    writer = csv.DictWriter(f, fieldnames=self._fieldnames)
                    writer.writeheader()
            except (IOError, PermissionError) as e:
                raise IOError(f"Failed to initialize CSV file: {e}")

    def save(self, task: Task) -> None:
        """
        Append a task to the CSV file.

        Opens file in append mode, writes the task, and closes immediately.
        This ensures data is written to disk and file is not kept open.

        Args:
            task: Task object to save

        Raises:
            IOError: If file cannot be opened or written to
            ValueError: If task data is invalid
        """
        if not os.path.exists(self.filepath):
            self.initialize()

        try:
            with open(self.filepath, "a", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=self._fieldnames)
                writer.writerow(task.to_dict())
        except IOError as e:
            raise IOError(f"Failed to save task: {e}")

    def load_all(self) -> List[Task]:
        """
        Load all tasks from the CSV file.

        Returns:
            List of Task objects. Empty list if file doesn't exist or is empty.

        Raises:
            IOError: If file cannot be read
            ValueError: If CSV data is malformed
        """
        if not os.path.exists(self.filepath):
            return []

        tasks = []

        try:
            with open(self.filepath, "r", newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)

                for row in reader:
                    try:
                        task = Task(
                            id=int(row["id"]),
                            title=row["title"],
                            done=row["done"] == "True",
                        )
                        tasks.append(task)
                    except (KeyError, ValueError) as e:
                        # Skip malformed rows but continue reading
                        print(f"Warning: Skipping malformed row: {e}")
                        continue

        except IOError as e:
            raise IOError(f"Failed to read CSV file: {e}")

        return tasks

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by ID.

        Args:
            task_id: ID of task to retrieve

        Returns:
            Task object if found, None otherwise
        """
        tasks = self.load_all()

        for task in tasks:
            if task.id == task_id:
                return task

        return None

    def save_all(self, tasks: List[Task]) -> None:
        """
        Overwrite CSV file with a list of tasks.

        WARNING: This replaces ALL existing data in the file.
        Use save() to append single tasks instead.

        Args:
            tasks: List of Task objects to save

        Raises:
            IOError: If file cannot be written to
        """
        try:
            with open(self.filepath, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=self._fieldnames)
                writer.writeheader()

                for task in tasks:
                    writer.writerow(task.to_dict())
        except IOError as e:
            raise IOError(f"Failed to save all tasks: {e}")

    def delete(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Loads all tasks, removes the one with matching ID,
        and rewrites the file.

        Args:
            task_id: ID of task to delete

        Returns:
            True if task was found and deleted, False otherwise

        Raises:
            IOError: If file operations fail
        """
        tasks = self.load_all()

        # Find and remove task
        original_count = len(tasks)
        tasks = [t for t in tasks if t.id != task_id]

        if len(tasks) == original_count:
            return False  # Task not found

        # Rewrite file without deleted task
        self.save_all(tasks)
        return True

    def update(self, task: Task) -> bool:
        """
        Update an existing task.

        Args:
            task: Task with updated data

        Returns:
            True if found and updated, False otherwise
        """
        tasks = self.load_all()

        for i, t in enumerate(tasks):
            if t.id == task.id:
                tasks[i] = task
                self.save_all(tasks)
                return True

        return False

    def get_next_id(self) -> int:
        """
        Get the next available task ID.

        Scans all existing tasks and returns max ID + 1.
        Returns 1 if no tasks exist.

        Returns:
            Next available ID (integer)
        """
        tasks = self.load_all()

        if not tasks:
            return 1

        max_id = max(t.id for t in tasks)
        return max_id + 1

    def count(self) -> int:
        """
        Count total number of tasks.

        Returns:
            Number of tasks in the file
        """
        return len(self.load_all())

    def clear(self) -> None:
        """
        Clear all tasks from the file.

        Removes all data and rewrites header only.

        WARNING: This deletes all task data!
        """
        self.save_all([])
