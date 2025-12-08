"""Tests for validation utilities."""

import pytest

from src.utils.validators import validate_title, validate_id


# ========== validate_title tests ==========

def test_validate_title_valid():
    """Test valid title."""

    is_valid, error_msg = validate_title("Buy Milk")

    assert is_valid is True
    assert error_msg == ""

def test_validate_title_empty():
    """Test empty title."""

    is_valid, error_msg = validate_title("")

    assert is_valid is False
    assert error_msg == "Title cannot be empty"

def test_validate_title_whitespace():
    """Test title with only whitespace."""

    is_valid, error_msg = validate_title("    ")

    assert is_valid is False
    assert error_msg == "Title cannot be empty"


def test_validate_title_too_long():
    """Test title exceeding 100 characters."""

    is_valid, error_msg = validate_title("a" * 101)

    assert is_valid is False
    assert error_msg == "Title must be at most 100 characters"

def test_validate_title_exactly_100():
    """Test title with exactly 100 characters."""
    is_valid, error_msg = validate_title("a" * 100)

    assert is_valid is True
    assert error_msg == ""

# ========== validate_id tests ==========

def test_validate_id_valid():
    """Test valid ID."""

    is_valid, error_msg = validate_id("1")

    assert is_valid is True
    assert error_msg == ""

def test_validate_id_empty():
    """Test empty ID."""
    is_valid, error_msg = validate_id("")

    assert is_valid is False
    assert error_msg == "ID cannot be empty"

def test_validate_id_whitespace():
    """Test ID with only whitespace."""

    is_valid, error_msg = validate_id("    ")

    assert is_valid is False
    assert error_msg == "ID cannot be empty"

def test_validate_id_not_number():
    """Test ID with non-numeric string."""

    is_valid, error_msg = validate_id("uno")

    assert is_valid is False
    assert error_msg == "ID must be a valid number"

def test_validate_id_zero():
    """Test ID with zero."""

    is_valid, error_msg = validate_id("0")

    assert is_valid is False
    assert error_msg == "ID must be positive"


def test_validate_id_negative():
    """Test ID with negative number."""

    is_valid, error_msg = validate_id("-5")

    assert is_valid is False
    assert error_msg == "ID must be positive"
