"""
Login Page Object Model
"""
from selenium.webdriver.common.by import By
from utils.base_page import BasePage

class LoginPage(BasePage):
    """Login page object model"""
    
    # Locators
    EMAIL_INPUT = (By.ID, "input-email")
    PASSWORD_INPUT = (By.ID, "input-password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "input[value='Login']")
    FORGOTTEN_PASSWORD_LINK = (By.LINK_TEXT, "Forgotten Password")
    CONTINUE_BUTTON = (By.LINK_TEXT, "Continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".alert.alert-danger")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".alert.alert-success")
    
    # Breadcrumb
    BREADCRUMB = (By.CSS_SELECTOR, ".breadcrumb")
    
    # Right column links
    RIGHT_COLUMN_LINKS = (By.CSS_SELECTOR, ".list-group a")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def navigate_to_login(self):
        """Navigate to login page"""
        self.open_url("https://demo.opencart.com/index.php?route=account/login")
    
    def enter_email(self, email):
        """Enter email address"""
        self.send_keys(self.EMAIL_INPUT, email)
    
    def enter_password(self, password):
        """Enter password"""
        self.send_keys(self.PASSWORD_INPUT, password)
    
    def click_login_button(self):
        """Click login button"""
        self.click_element(self.LOGIN_BUTTON)
    
    def login(self, email, password):
        """Perform login with email and password"""
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()
    
    def click_forgotten_password(self):
        """Click forgotten password link"""
        self.click_element(self.FORGOTTEN_PASSWORD_LINK)
    
    def click_continue_button(self):
        """Click continue button for new customer registration"""
        self.click_element(self.CONTINUE_BUTTON)
    
    def get_error_message(self):
        """Get error message text"""
        if self.is_element_present(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return None
    
    def get_success_message(self):
        """Get success message text"""
        if self.is_element_present(self.SUCCESS_MESSAGE):
            return self.get_text(self.SUCCESS_MESSAGE)
        return None
    
    def is_login_page_loaded(self):
        """Check if login page is loaded"""
        return self.is_element_present(self.EMAIL_INPUT) and self.is_element_present(self.PASSWORD_INPUT)
    
    def get_page_title(self):
        """Get page title"""
        return self.get_title()
    
    def is_error_displayed(self):
        """Check if error message is displayed"""
        return self.is_element_visible(self.ERROR_MESSAGE)
    
    def clear_email_field(self):
        """Clear email input field"""
        email_field = self.find_element(self.EMAIL_INPUT)
        email_field.clear()
    
    def clear_password_field(self):
        """Clear password input field"""
        password_field = self.find_element(self.PASSWORD_INPUT)
        password_field.clear()
    
    def get_breadcrumb_text(self):
        """Get breadcrumb text"""
        return self.get_text(self.BREADCRUMB)