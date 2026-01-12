import pytest
from src.user_flags import FlagManager


def test_flag_update_consistency():
    """
    Tests that updating a flag is immediately reflected in subsequent reads.

    The original test could observe the old value if the cache still contained
    a fresh entry. The implementation now updates the cache on writes so this
    test is deterministic without sleeps.
    """
    manager = FlagManager()

    # 1. Initialize and cache the value
    manager.set_flag("dark_mode", False)
    assert manager.get_flag("dark_mode") is False

    # 2. Update the value
    manager.set_flag("dark_mode", True)

    # 3. Verify update — deterministic because set_flag keeps the cache updated
    assert manager.get_flag("dark_mode") is True
