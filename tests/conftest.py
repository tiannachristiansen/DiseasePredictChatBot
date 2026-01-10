"""Test configuration and fixtures"""

from pathlib import Path

import pytest


@pytest.fixture
def project_root():
    """Get project root directory"""
    return Path(__file__).parent.parent


@pytest.fixture
def test_data_dir(project_root):
    """Get test data directory"""
    test_dir = project_root / "tests" / "data"
    test_dir.mkdir(exist_ok=True)
    return test_dir
