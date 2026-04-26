# University Student Login - Selenium Test Setup

## Overview
This directory contains automated Selenium tests for the University Student Login page. The tests cover UI functionality, form validation, error handling, and responsive design.

## Project Structure
```
tests/
├── test_login.py      # Main test suite for login page
├── conftest.py        # Pytest configuration
├── requirements.txt   # Python dependencies
└── reports/           # Test reports (generated)
```

## Prerequisites
- Python 3.8+
- Node.js and npm (for running the dev server)
- Google Chrome browser

## Installation

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the Development Server
In the project root directory:
```bash
npm run dev
```

The app will be available at `http://localhost:5173`

## Running the Tests

### Run All Tests
```bash
pytest tests/test_login.py -v
```

### Run Tests with HTML Report
```bash
pytest tests/test_login.py -v --html=reports/report.html --self-contained-html
```

### Run Specific Test
```bash
pytest tests/test_login.py::TestLoginPage::test_valid_login_submission -v
```

### Run Tests in Headless Mode
Edit `tests/test_login.py` and uncomment:
```python
# options.add_argument('--headless')
```

### Run Tests with Markers
```bash
# Run smoke tests only
pytest tests/test_login.py -m smoke -v

# Run regression tests only
pytest tests/test_login.py -m regression -v
```

## Test Coverage

### Page Load Tests
- `test_page_title_and_elements` - Verifies page loads correctly
- `test_email_input_exists` - Checks email input field
- `test_password_input_exists` - Checks password input field
- `test_login_button_exists` - Verifies login button

### Validation Tests
- `test_invalid_email_validation` - Tests invalid email format
- `test_empty_email_validation` - Tests missing email
- `test_empty_password_validation` - Tests missing password
- `test_short_password_validation` - Tests password length validation

### Functionality Tests
- `test_valid_login_submission` - Tests successful login
- `test_remember_me_checkbox` - Tests remember me functionality
- `test_form_input_placeholder_text` - Verifies placeholder text
- `test_form_labels_exist` - Checks form labels

### Design Tests
- `test_responsive_design` - Tests mobile responsiveness
- `test_error_message_styling` - Verifies error styling

## Key Features of Login Page

✅ **Professional UI Design**
- Gradient background with university branding
- Responsive design (mobile, tablet, desktop)
- Smooth animations and transitions
- Icons and visual feedback

✅ **Form Validation**
- Email format validation
- Password length validation (min 6 characters)
- Real-time error clearing on input change
- Clear error messages with icons

✅ **User Experience**
- Loading state with spinner
- Success message on login
- Remember me checkbox
- Forgot password link
- Sign up link for new users
- Accessibility features (labels, ids, ARIA)

✅ **Security Considerations**
- Password field masking
- Client-side validation
- University email requirement
- HTTPS ready (when deployed)

## Troubleshooting

### WebDriver Issues
If you encounter WebDriver issues:
```bash
# Remove old driver and reinstall
pip install --upgrade webdriver-manager
```

### Port Already in Use
If port 5173 is already in use:
1. Kill the process using the port
2. Or change the port in `LOGIN_URL` constant

### Selenium Timeout
If tests timeout:
1. Increase wait time in `WebDriverWait(driver, 10)`
2. Check if dev server is running
3. Verify login page is accessible at http://localhost:5173/login

### Chrome Driver Version
Ensure Chrome browser and ChromeDriver versions match:
```bash
# Check Chrome version
# macOS: /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome --version
# The webdriver-manager should handle this automatically
```

## Configuration

### Update Login URL
Edit `tests/test_login.py`:
```python
LOGIN_URL = "http://localhost:5173/login"  # Change this
```

### Adjust Browser Options
Edit the `driver` fixture in `test_login.py` to add:
```python
options.add_argument('--headless')  # Run without browser window
options.add_argument('--start-maximized')  # Start maximized
options.add_argument('--incognito')  # Run in incognito mode
```

## Continuous Integration

### GitHub Actions Example
Create `.github/workflows/test.yml`:
```yaml
name: Selenium Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      
      - name: Install dependencies
        run: pip install -r requirements.txt
      
      - name: Start dev server
        run: npm install && npm run dev &
        
      - name: Run Selenium tests
        run: pytest tests/test_login.py -v --html=reports/report.html
```

## Performance Tips

1. **Run tests in headless mode** for faster execution
2. **Use markers** to run specific test categories
3. **Parallelize tests** with pytest-xdist:
   ```bash
   pytest tests/test_login.py -n auto
   ```

## Best Practices

- Keep selectors updated when UI changes
- Use data-testid for more stable selectors
- Add explicit waits for async operations
- Generate HTML reports for CI/CD pipelines
- Run tests in CI/CD before deployment

## Resources

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Pytest Documentation](https://docs.pytest.org/)
- [WebDriver Manager](https://github.com/SergeyPirogov/webdriver_manager)

## Support

For issues or questions:
1. Check test output and error messages
2. Review browser console (dev tools)
3. Increase verbosity: `pytest -vv`
4. Enable headless mode to watch execution
