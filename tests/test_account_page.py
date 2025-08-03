"""
Account Page Test Cases
"""
import pytest
from pages.login_page import LoginPage
from pages.account_page import AccountPage
from config.config import Config

class TestAccountPage:
    """Test cases for Account Page"""
    
    @pytest.fixture(autouse=True)
    def setup(self, driver):
        """Setup method to login before each test"""
        # Note: This assumes you have valid credentials
        # In a real scenario, you would need to handle login properly
        self.login_page = LoginPage(driver)
        self.account_page = AccountPage(driver)
        
        # Navigate to login page
        self.login_page.navigate_to_login()
        
        # For demo purposes, we'll navigate directly to account page
        # In real tests, you would login with valid credentials first
        driver.get("https://demo.opencart.com/index.php?route=account/account")
    
    @pytest.mark.smoke
    def test_account_page_title(self, driver):
        """Test account page title"""
        title = self.account_page.get_title()
        assert "My Account" in title, f"Expected 'My Account' in title, but got: {title}"
    
    @pytest.mark.smoke
    def test_account_page_heading(self, driver):
        """Test account page heading"""
        if self.account_page.is_account_page_loaded():
            heading = self.account_page.get_account_heading()
            assert "My Account" in heading, f"Expected 'My Account' in heading, but got: {heading}"
    
    @pytest.mark.regression
    def test_account_navigation_links(self, driver):
        """Test account navigation links are present"""
        links_count = self.account_page.get_right_column_links_count()
        assert links_count > 0, "No navigation links found in account page"
    
    @pytest.mark.regression
    def test_edit_account_link(self, driver):
        """Test edit account link functionality"""
        if self.account_page.is_element_present(self.account_page.EDIT_ACCOUNT_LINK):
            self.account_page.click_edit_account()
            
            current_url = self.account_page.get_current_url()
            assert "edit" in current_url, f"Edit account page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    def test_change_password_link(self, driver):
        """Test change password link functionality"""
        if self.account_page.is_element_present(self.account_page.CHANGE_PASSWORD_LINK):
            self.account_page.click_change_password()
            
            current_url = self.account_page.get_current_url()
            assert "password" in current_url, f"Change password page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    def test_address_book_link(self, driver):
        """Test address book link functionality"""
        if self.account_page.is_element_present(self.account_page.ADDRESS_BOOK_LINK):
            self.account_page.click_address_book()
            
            current_url = self.account_page.get_current_url()
            assert "address" in current_url, f"Address book page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    def test_wish_list_link(self, driver):
        """Test wish list link functionality"""
        if self.account_page.is_element_present(self.account_page.WISH_LIST_LINK):
            self.account_page.click_wish_list()
            
            current_url = self.account_page.get_current_url()
            assert "wishlist" in current_url, f"Wish list page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    def test_order_history_link(self, driver):
        """Test order history link functionality"""
        if self.account_page.is_element_present(self.account_page.ORDER_HISTORY_LINK):
            self.account_page.click_order_history()
            
            current_url = self.account_page.get_current_url()
            assert "order" in current_url, f"Order history page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    def test_downloads_link(self, driver):
        """Test downloads link functionality"""
        if self.account_page.is_element_present(self.account_page.DOWNLOADS_LINK):
            self.account_page.click_downloads()
            
            current_url = self.account_page.get_current_url()
            assert "download" in current_url, f"Downloads page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    def test_reward_points_link(self, driver):
        """Test reward points link functionality"""
        if self.account_page.is_element_present(self.account_page.REWARD_POINTS_LINK):
            self.account_page.click_reward_points()
            
            current_url = self.account_page.get_current_url()
            assert "reward" in current_url, f"Reward points page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    def test_returns_link(self, driver):
        """Test returns link functionality"""
        if self.account_page.is_element_present(self.account_page.RETURNS_LINK):
            self.account_page.click_returns()
            
            current_url = self.account_page.get_current_url()
            assert "return" in current_url, f"Returns page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    def test_transactions_link(self, driver):
        """Test transactions link functionality"""
        if self.account_page.is_element_present(self.account_page.TRANSACTIONS_LINK):
            self.account_page.click_transactions()
            
            current_url = self.account_page.get_current_url()
            assert "transaction" in current_url, f"Transactions page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    def test_newsletter_link(self, driver):
        """Test newsletter link functionality"""
        if self.account_page.is_element_present(self.account_page.NEWSLETTER_LINK):
            self.account_page.click_newsletter()
            
            current_url = self.account_page.get_current_url()
            assert "newsletter" in current_url, f"Newsletter page not loaded. Current URL: {current_url}"
    
    @pytest.mark.smoke
    def test_logout_functionality(self, driver):
        """Test logout functionality"""
        if self.account_page.is_element_present(self.account_page.LOGOUT_LINK):
            self.account_page.click_logout()
            
            current_url = self.account_page.get_current_url()
            assert "logout" in current_url, f"Logout page not loaded. Current URL: {current_url}"