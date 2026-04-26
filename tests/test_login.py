import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


@pytest.fixture
def driver():
    """Initialize the Chrome WebDriver"""
    options = webdriver.ChromeOptions()
    # Uncomment the line below to run in headless mode (no UI)
    # options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    
    yield driver
    
    # Cleanup
    driver.quit()


class TestLoginPage:
    """Test suite for the University Student Login Page"""
    
    LOGIN_URL = "http://localhost:5173/login"  # Change to your dev server URL
    
    # Locators
    EMAIL_INPUT = (By.TEST_ID, "email-input")
    PASSWORD_INPUT = (By.TEST_ID, "password-input")
    LOGIN_BUTTON = (By.TEST_ID, "login-button")
    REMEMBER_CHECKBOX = (By.TEST_ID, "remember-checkbox")
    
    def test_page_title_and_elements(self, driver):
        """Test if login page loads with correct title and elements"""
        driver.get(self.LOGIN_URL)
        
        # Wait for the page to load
        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "form")))
        
        # Check page title
        assert "University Portal" in driver.page_source
        
        # Check if form exists
        form = driver.find_element(By.TAG_NAME, "form")
        assert form is not None
        
    def test_email_input_exists(self, driver):
        """Test if email input field exists"""
        driver.get(self.LOGIN_URL)
        
        email_input = driver.find_element(By.ID, "email")
        assert email_input is not None
        assert email_input.get_attribute("placeholder") == "student@university.edu"
        
    def test_password_input_exists(self, driver):
        """Test if password input field exists"""
        driver.get(self.LOGIN_URL)
        
        password_input = driver.find_element(By.ID, "password")
        assert password_input is not None
        assert password_input.get_attribute("placeholder") == "Enter your password"
        
    def test_login_button_exists(self, driver):
        """Test if login button exists and is clickable"""
        driver.get(self.LOGIN_URL)
        
        login_button = driver.find_element(By.ID, "login-button")
        assert login_button is not None
        assert login_button.is_enabled()
        
    def test_invalid_email_validation(self, driver):
        """Test email validation with invalid email"""
        driver.get(self.LOGIN_URL)
        
        email_input = driver.find_element(By.ID, "email")
        password_input = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.ID, "login-button")
        
        # Enter invalid email and valid password
        email_input.send_keys("invalid-email")
        password_input.send_keys("password123")
        
        # Click login button
        login_button.click()
        
        # Wait for error message to appear
        wait = WebDriverWait(driver, 5)
        error_messages = wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "text-red-600"))
        )
        
        # Check if error message for invalid email is shown
        assert any("valid email" in msg.text for msg in error_messages)
        
    def test_empty_email_validation(self, driver):
        """Test email validation when email field is empty"""
        driver.get(self.LOGIN_URL)
        
        password_input = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.ID, "login-button")
        
        # Enter only password
        password_input.send_keys("password123")
        
        # Click login button
        login_button.click()
        
        # Wait for error message
        wait = WebDriverWait(driver, 5)
        error_messages = wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "text-red-600"))
        )
        
        # Check if error message for required email is shown
        assert any("required" in msg.text for msg in error_messages)
        
    def test_empty_password_validation(self, driver):
        """Test password validation when password field is empty"""
        driver.get(self.LOGIN_URL)
        
        email_input = driver.find_element(By.ID, "email")
        login_button = driver.find_element(By.ID, "login-button")
        
        # Enter only email
        email_input.send_keys("student@university.edu")
        
        # Click login button
        login_button.click()
        
        # Wait for error message
        wait = WebDriverWait(driver, 5)
        error_messages = wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "text-red-600"))
        )
        
        # Check if error message for required password is shown
        assert any("required" in msg.text for msg in error_messages)
        
    def test_short_password_validation(self, driver):
        """Test password validation when password is too short"""
        driver.get(self.LOGIN_URL)
        
        email_input = driver.find_element(By.ID, "email")
        password_input = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.ID, "login-button")
        
        # Enter valid email but short password
        email_input.send_keys("student@university.edu")
        password_input.send_keys("123")
        
        # Click login button
        login_button.click()
        
        # Wait for error message
        wait = WebDriverWait(driver, 5)
        error_messages = wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "text-red-600"))
        )
        
        # Check if error message for password length is shown
        assert any("6 characters" in msg.text for msg in error_messages)
        
    def test_valid_login_submission(self, driver):
        """Test valid login submission"""
        driver.get(self.LOGIN_URL)
        
        email_input = driver.find_element(By.ID, "email")
        password_input = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.ID, "login-button")
        
        # Enter valid credentials
        email_input.send_keys("student@university.edu")
        password_input.send_keys("password123")
        
        # Click login button
        login_button.click()
        
        # Wait for success message
        wait = WebDriverWait(driver, 10)
        success_message = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "text-green-800"))
        )
        
        assert "successful" in success_message.text.lower()
        
    def test_remember_me_checkbox(self, driver):
        """Test if remember me checkbox works"""
        driver.get(self.LOGIN_URL)
        
        remember_checkbox = driver.find_element(By.ID, "remember-checkbox")
        assert remember_checkbox is not None
        
        # Click the checkbox
        remember_checkbox.click()
        
        # Check if it's selected
        assert remember_checkbox.is_selected()
        
    def test_form_input_placeholder_text(self, driver):
        """Test if form inputs have correct placeholder text"""
        driver.get(self.LOGIN_URL)
        
        email_input = driver.find_element(By.ID, "email")
        password_input = driver.find_element(By.ID, "password")
        
        assert email_input.get_attribute("placeholder") == "student@university.edu"
        assert password_input.get_attribute("placeholder") == "Enter your password"
        
    def test_form_labels_exist(self, driver):
        """Test if form labels exist"""
        driver.get(self.LOGIN_URL)
        
        labels = driver.find_elements(By.TAG_NAME, "label")
        label_texts = [label.text for label in labels]
        
        assert any("University Email" in text for text in label_texts)
        assert any("Password" in text for text in label_texts)
        
    def test_responsive_design(self, driver):
        """Test if page is responsive (mobile view)"""
        # Test mobile view (375px width)
        driver.set_window_size(375, 667)
        driver.get(self.LOGIN_URL)
        
        # Check if form is visible
        form = driver.find_element(By.TAG_NAME, "form")
        assert form.is_displayed()
        
        # Check if button is full width
        login_button = driver.find_element(By.ID, "login-button")
        assert "w-full" in login_button.get_attribute("class")
        
    def test_error_message_styling(self, driver):
        """Test if error messages are properly styled"""
        driver.get(self.LOGIN_URL)
        
        email_input = driver.find_element(By.ID, "email")
        login_button = driver.find_element(By.ID, "login-button")
        
        # Submit empty form
        login_button.click()
        
        # Wait for error messages
        wait = WebDriverWait(driver, 5)
        error_messages = wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "text-red-600"))
        )
        
        # Check if error messages have proper styling
        for error in error_messages:
            assert "text-red-600" in error.get_attribute("class")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--html=report.html", "--self-contained-html"])
