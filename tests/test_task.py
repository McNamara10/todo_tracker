"""Tests for Task model."""

import pytest

from src.models.task import Task


def test_task_creation():
    """Test creating a task with all fields."""
    task = Task(id=1, title="Buy milk", done=False)

    assert task.id == 1
    assert task.title == "Buy milk"
    assert task.done == False


def test_task_equality():
    """Test that tasks with same values are equal."""
    task1 = Task(id=1, title="Buy milk", done=False)
    task2 = Task(id=1, title="Buy milk", done=False)
    task3 = Task(id=2, title="Buy milk", done=False)

    assert task1 == task2
    assert task1 != task3


def test_task_representation():
    """Test task string representation."""
    task = Task(id=1, title="Buy milk", done=False)

    repr_str = repr(task)
    assert "Task" in repr_str
    assert "1" in repr_str
    assert "Buy milk" in repr_str


def test_task_done_status():
    """Test both done states."""
    pending = Task(id=1, title="Task 1", done=False)
    completed = Task(id=2, title="Task 2", done=True)

    assert pending.done == False
    assert completed.done == True
