"""Unit tests for TaskStorage class."""

import pytest
from pathlib import Path

from src.storage.csv_storage import TaskStorage
from src.models.task import Task


class TestTaskStorageInitialization:
    """Test cases for TaskStorage initialization and file creation."""

    def test_initialize_creates_file_with_header(self, tmp_path):
        """Test that initialize creates file with proper header."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))

        storage.initialize()

        assert filepath.exists()

        with open(filepath, 'r') as f:
            header = f.readline().strip()
            assert header == "id,title,done"

    def test_initialize_creates_directory_if_not_exists(self, tmp_path):
        """Test that initialize creates parent directories."""
        filepath = tmp_path / "data" / "tasks.csv"
        storage = TaskStorage(str(filepath))

        storage.initialize()

        assert filepath.parent.exists()
        assert filepath.exists()

    def test_initialize_does_not_overwrite_existing_data(self, tmp_path):
        """Test that initialize doesn't overwrite existing tasks."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))

        storage.initialize()
        task = Task(1, "Buy milk", False)
        storage.save(task)

        storage.initialize()

        tasks = storage.load_all()
        assert len(tasks) == 1


class TestTaskStorageSave:
    """Test cases for saving tasks."""

    def test_save_single_task(self, tmp_path):
        """Test saving a single task."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        task = Task(1, "Buy milk", False)
        storage.save(task)

        tasks = storage.load_all()
        assert len(tasks) == 1
        assert tasks[0].id == 1
        assert tasks[0].title == "Buy milk"
        assert tasks[0].done == False

    def test_save_multiple_tasks(self, tmp_path):
        """Test saving multiple tasks."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        tasks_to_save = [
            Task(1, "Buy milk", False),
            Task(2, "Study Python", False),
            Task(3, "Call mom", True)
        ]

        for t in tasks_to_save:
            storage.save(t)

        loaded = storage.load_all()
        assert len(loaded) == 3
        assert loaded[0].title == "Buy milk"
        assert loaded[1].title == "Study Python"
        assert loaded[2].title == "Call mom"

    def test_save_auto_initializes_if_file_not_exists(self, tmp_path):
        """Test that save creates file if it doesn't exist."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))

        task = Task(1, "Buy milk", False)
        storage.save(task)

        assert filepath.exists()
        tasks = storage.load_all()
        assert len(tasks) == 1


class TestTaskStorageLoad:
    """Test cases for loading tasks."""

    def test_load_all_from_existing_file(self, tmp_path):
        """Test loading all tasks from file."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        for i in range(1, 4):
            storage.save(Task(i, f"Task {i}", False))

        tasks = storage.load_all()

        assert len(tasks) == 3
        assert all(isinstance(t, Task) for t in tasks)

    def test_load_all_empty_file_returns_empty_list(self, tmp_path):
        """Test that empty file returns empty list."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        tasks = storage.load_all()

        assert tasks == []

    def test_load_all_nonexistent_file_returns_empty_list(self, tmp_path):
        """Test that non-existent file returns empty list."""
        filepath = tmp_path / "nonexistent.csv"
        storage = TaskStorage(str(filepath))

        tasks = storage.load_all()

        assert tasks == []


class TestTaskStorageDelete:
    """Test cases for deleting tasks."""

    def test_delete_existing_task(self, tmp_path):
        """Test deleting an existing task."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        for i in range(1, 4):
            storage.save(Task(i, f"Task {i}", False))

        result = storage.delete(2)

        assert result == True
        tasks = storage.load_all()
        assert len(tasks) == 2
        assert tasks[0].id == 1
        assert tasks[1].id == 3

    def test_delete_nonexistent_task_returns_false(self, tmp_path):
        """Test deleting non-existent task returns False."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        storage.save(Task(1, "Buy milk", False))

        result = storage.delete(999)

        assert result == False
        assert len(storage.load_all()) == 1


class TestTaskStorageGetById:
    """Test cases for getting task by ID."""

    def test_get_by_id_existing(self, tmp_path):
        """Test getting an existing task by ID."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        storage.save(Task(1, "Buy milk", False))
        storage.save(Task(2, "Study", False))

        task = storage.get_by_id(2)

        assert task is not None
        assert task.id == 2
        assert task.title == "Study"

    def test_get_by_id_nonexistent_returns_none(self, tmp_path):
        """Test getting non-existent task returns None."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        task = storage.get_by_id(999)

        assert task is None


class TestTaskStorageUpdate:
    """Test cases for updating tasks."""

    def test_update_existing_task(self, tmp_path):
        """Test updating an existing task."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        storage.save(Task(1, "Buy milk", False))
        storage.save(Task(2, "Study", False))

        result = storage.update(Task(2, "Study Python", True))

        assert result == True
        task = storage.get_by_id(2)
        assert task.title == "Study Python"
        assert task.done == True

    def test_update_nonexistent_returns_false(self, tmp_path):
        """Test updating non-existent task returns False."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        result = storage.update(Task(999, "New task", False))

        assert result == False


class TestTaskStorageGetNextId:
    """Test cases for getting next available ID."""

    def test_get_next_id_empty_file_returns_one(self, tmp_path):
        """Test that empty file returns ID 1."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        next_id = storage.get_next_id()

        assert next_id == 1

    def test_get_next_id_with_tasks(self, tmp_path):
        """Test getting next ID with existing tasks."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        storage.save(Task(1, "Task 1", False))
        storage.save(Task(2, "Task 2", False))
        storage.save(Task(5, "Task 5", False))

        next_id = storage.get_next_id()

        assert next_id == 6


class TestTaskStorageSaveAll:
    """Test cases for save_all method."""

    def test_save_all_overwrites_file(self, tmp_path):
        """Test that save_all overwrites existing data."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        storage.save(Task(1, "Old 1", False))
        storage.save(Task(2, "Old 2", False))

        new_tasks = [
            Task(10, "New 1", False),
            Task(11, "New 2", True)
        ]
        storage.save_all(new_tasks)

        loaded = storage.load_all()
        assert len(loaded) == 2
        assert loaded[0].id == 10
        assert loaded[1].id == 11


class TestTaskStorageHelperMethods:
    """Test cases for helper methods."""

    def test_count_returns_correct_number(self, tmp_path):
        """Test count method."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        for i in range(1, 6):
            storage.save(Task(i, f"Task {i}", False))

        count = storage.count()

        assert count == 5

    def test_clear_removes_all_data(self, tmp_path):
        """Test clear method."""
        filepath = tmp_path / "test_tasks.csv"
        storage = TaskStorage(str(filepath))
        storage.initialize()

        storage.save(Task(1, "Task 1", False))
        storage.save(Task(2, "Task 2", False))

        storage.clear()

        tasks = storage.load_all()
        assert len(tasks) == 0
        assert Path(filepath).exists()
