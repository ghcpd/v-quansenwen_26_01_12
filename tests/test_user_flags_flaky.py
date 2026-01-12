import pytest
from src.user_flags import FlagManager

def test_flag_update_consistency():
    """
    Tests that updating a flag is immediately reflected in subsequent reads.
    """
    manager = FlagManager()
    
    # 1. Initialize and cache the value
    manager.set_flag("dark_mode", False)
    assert manager.get_flag("dark_mode") is False
    
    # 2. Update the value
    manager.set_flag("dark_mode", True)
    
    # 3. Verify update
    assert manager.get_flag("dark_mode") is True
