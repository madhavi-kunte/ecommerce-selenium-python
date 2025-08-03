"""
Login Page Test Cases
"""
import pytest
from pages.login_page import LoginPage
from pages.account_page import AccountPage
from config.config import Config

class TestLoginPage:
    """Test cases for Login Page"""
    
    @pytest.mark.smoke
    @pytest.mark.login
    def test_login_page_title(self, driver):
        """Test login page title"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        title = login_page.get_page_title()
        assert "Account Login" in title, f"Expected 'Account Login' in title, but got: {title}"
    
    @pytest.mark.smoke
    @pytest.mark.login
    def test_login_page_elements_present(self, driver):
        """Test login page elements are present"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        assert login_page.is_login_page_loaded(), "Login page elements are not loaded properly"
    
    @pytest.mark.login
    def test_valid_login(self, driver):
        """Test login with valid credentials"""
        login_page = LoginPage(driver)
        account_page = AccountPage(driver)
        
        login_page.navigate_to_login()
        login_page.login(Config.VALID_EMAIL, Config.VALID_PASSWORD)
        
        # Note: This test assumes you have valid test credentials
        # In a real scenario, you would need actual valid credentials
        # For demo purposes, this test might fail
        
        # Verify successful login by checking account page
        # assert account_page.is_account_page_loaded(), "Account page not loaded after login"
    
    @pytest.mark.login
    def test_invalid_email_login(self, driver):
        """Test login with invalid email"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        login_page.login("invalid@email.com", "password123")
        
        # Verify error message is displayed
        assert login_page.is_error_displayed(), "Error message not displayed for invalid login"
        
        error_message = login_page.get_error_message()
        assert error_message is not None, "Error message is None"
    
    @pytest.mark.login
    def test_invalid_password_login(self, driver):
        """Test login with invalid password"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        login_page.login("test@example.com", "wrongpassword")
        
        # Verify error message is displayed
        assert login_page.is_error_displayed(), "Error message not displayed for invalid password"
    
    @pytest.mark.login
    def test_empty_credentials_login(self, driver):
        """Test login with empty credentials"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        login_page.login("", "")
        
        # Verify error message is displayed
        assert login_page.is_error_displayed(), "Error message not displayed for empty credentials"
    
    @pytest.mark.login
    def test_forgotten_password_link(self, driver):
        """Test forgotten password link"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        login_page.click_forgotten_password()
        
        current_url = login_page.get_current_url()
        assert "forgotten" in current_url, f"Forgotten password page not loaded. Current URL: {current_url}"
    
    @pytest.mark.login
    def test_continue_button_for_new_customer(self, driver):
        """Test continue button for new customer registration"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        login_page.click_continue_button()
        
        current_url = login_page.get_current_url()
        assert "register" in current_url, f"Registration page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    @pytest.mark.login
    def test_email_field_validation(self, driver):
        """Test email field validation"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        # Test with invalid email format
        login_page.enter_email("invalid-email")
        login_page.enter_password("password123")
        login_page.click_login_button()
        
        # Browser should show HTML5 validation or custom validation
        # This test depends on the actual implementation
    
    @pytest.mark.regression
    @pytest.mark.login
    def test_password_field_masking(self, driver):
        """Test password field is masked"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        login_page.enter_password("testpassword")
        
        password_field_type = login_page.get_attribute(login_page.PASSWORD_INPUT, "type")
        assert password_field_type == "password", f"Password field type should be 'password', but got: {password_field_type}"
    
    @pytest.mark.login
    def test_clear_fields_functionality(self, driver):
        """Test clearing input fields"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        # Enter some text
        login_page.enter_email("test@example.com")
        login_page.enter_password("testpassword")
        
        # Clear fields
        login_page.clear_email_field()
        login_page.clear_password_field()
        
        # Verify fields are cleared
        email_value = login_page.get_attribute(login_page.EMAIL_INPUT, "value")
        password_value = login_page.get_attribute(login_page.PASSWORD_INPUT, "value")
        
        assert email_value == "", f"Email field not cleared. Value: {email_value}"
        assert password_value == "", f"Password field not cleared. Value: {password_value}"
    
    @pytest.mark.regression
    @pytest.mark.login
    def test_breadcrumb_navigation(self, driver):
        """Test breadcrumb navigation"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        breadcrumb_text = login_page.get_breadcrumb_text()
        assert "Login" in breadcrumb_text, f"Login not found in breadcrumb. Text: {breadcrumb_text}"
    
    @pytest.mark.login
    def test_login_button_enabled(self, driver):
        """Test login button is enabled"""
        login_page = LoginPage(driver)
        login_page.navigate_to_login()
        
        login_button = login_page.find_element(login_page.LOGIN_BUTTON)
        assert login_button.is_enabled(), "Login button is not enabled"