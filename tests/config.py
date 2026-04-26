"""
University Student Login Page - Selenium Test Configuration
This file demonstrates how to configure and run tests with different options
"""

import os
import json
from pathlib import Path

# Test Configuration
TEST_CONFIG = {
    "test_environment": "local",  # local, staging, production
    "browser": "chrome",          # chrome, firefox, edge
    "headless": False,             # Run without browser UI
    "screenshot_on_failure": True, # Save screenshots on failure
    "wait_timeout": 10,            # Default wait time in seconds
    "dev_server_url": "http://localhost:5173",
    "login_page_url": "http://localhost:5173/login",
}

# Test Markers
MARKERS = {
    "smoke": "Smoke tests for basic functionality",
    "regression": "Regression tests",
    "ui": "UI/frontend tests",
    "validation": "Form validation tests",
    "responsive": "Responsive design tests",
}

# Browser Options
BROWSER_OPTIONS = {
    "chrome": {
        "disable_gpu": "--disable-gpu",
        "no_sandbox": "--no-sandbox",
        "disable_dev_shm": "--disable-dev-shm-usage",
        "headless": "--headless",
        "window_size": "--window-size=1920,1080",
    }
}

# Test Data
TEST_DATA = {
    "valid_email": "student@university.edu",
    "valid_password": "password123",
    "invalid_email": "invalid-email",
    "short_password": "123",
    "university_name": "University Portal",
    "page_title": "Student Login",
}

# Selectors (using data-testid for stability)
SELECTORS = {
    "email_input": "email-input",
    "password_input": "password-input",
    "login_button": "login-button",
    "remember_checkbox": "remember-checkbox",
    "error_messages": "text-red-600",
    "success_message": "text-green-800",
}

def get_config():
    """Get test configuration"""
    return TEST_CONFIG

def get_test_data():
    """Get test data"""
    return TEST_DATA

def get_selectors():
    """Get element selectors"""
    return SELECTORS

def setup_test_environment():
    """Setup test environment"""
    # Create reports directory
    reports_dir = Path("tests/reports")
    reports_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"✓ Test environment setup complete")
    print(f"  - Reports directory: {reports_dir}")
    print(f"  - Dev server URL: {TEST_CONFIG['dev_server_url']}")
    print(f"  - Login page: {TEST_CONFIG['login_page_url']}")
    
def print_config():
    """Print current configuration"""
    print("\n" + "="*50)
    print("Test Configuration")
    print("="*50)
    for key, value in TEST_CONFIG.items():
        print(f"{key:.<30} {value}")
    print("="*50 + "\n")

if __name__ == "__main__":
    print_config()
    setup_test_environment()
