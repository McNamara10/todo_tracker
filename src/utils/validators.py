"""Validation utilities for todo tracker."""

from typing import Tuple


def validate_title(title: str) -> Tuple[bool, str]:
    """
    Validate task title.

    Args:
        title: Task title to validate

    Returns:
        Tuple of (is_valid, error_message):
        - is_valid: True if valid, False otherwise
        - error_message: Empty string if valid, error description otherwise

    Examples:
        >>> validate_title("Buy milk")
        (True, '')
        >>> validate_title("")
        (False, 'Title cannot be empty')
        >>> validate_title("a" * 101)
        (False, 'Title must be at most 100 characters')
    """
    if not title.strip():
        return False, "Title cannot be empty"

    if len(title) > 100:
        return False, "Title must be at most 100 characters"

    return True, ""


def validate_id(id_str: str) -> Tuple[bool, str]:
    """
    Validate task ID.

    Args:
        id_str: Task ID as string to validate

    Returns:
        Tuple of (is_valid, error_message):
        - is_valid: True if valid, False otherwise
        - error_message: Empty string if valid, error description otherwise

    Examples:
        >>> validate_id("5")
        (True, '')
        >>> validate_id("")
        (False, 'ID cannot be empty')
        >>> validate_id("abc")
        (False, 'ID must be a valid number')
        >>> validate_id("0")
        (False, 'ID must be positive')
        >>> validate_id("-5")
        (False, 'ID must be positive')
    """
    if not id_str.strip():
        return False, "ID cannot be empty"

    try:
        id_num = int(id_str)
    except ValueError:
        return False, "ID must be a valid number"

    if id_num <= 0:
        return False, "ID must be positive"

    return True, ""
