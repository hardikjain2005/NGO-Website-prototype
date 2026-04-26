"""
Pytest configuration file for Selenium tests
"""
import pytest
import os
from datetime import datetime


def pytest_configure(config):
    """Configure pytest with custom settings"""
    config.addinivalue_line(
        "markers", "smoke: mark test as a smoke test"
    )
    config.addinivalue_line(
        "markers", "regression: mark test as a regression test"
    )
    config.addinivalue_line(
        "markers", "ui: mark test as a UI test"
    )


@pytest.fixture(scope="session")
def test_session_id():
    """Create a session ID for test run"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


@pytest.fixture(scope="session")
def reports_dir():
    """Create reports directory if it doesn't exist"""
    reports_path = os.path.join(os.path.dirname(__file__), "reports")
    os.makedirs(reports_path, exist_ok=True)
    return reports_path
