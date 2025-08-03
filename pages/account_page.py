"""
Account Page Object Model
"""
from selenium.webdriver.common.by import By
from utils.base_page import BasePage

class AccountPage(BasePage):
    """Account page object model"""
    
    # Locators
    ACCOUNT_HEADING = (By.CSS_SELECTOR, "#content h2")
    LOGOUT_LINK = (By.LINK_TEXT, "Logout")
    EDIT_ACCOUNT_LINK = (By.LINK_TEXT, "Edit Account")
    CHANGE_PASSWORD_LINK = (By.LINK_TEXT, "Password")
    ADDRESS_BOOK_LINK = (By.LINK_TEXT, "Address Book")
    WISH_LIST_LINK = (By.LINK_TEXT, "Wish List")
    ORDER_HISTORY_LINK = (By.LINK_TEXT, "Order History")
    DOWNLOADS_LINK = (By.LINK_TEXT, "Downloads")
    RECURRING_PAYMENTS_LINK = (By.LINK_TEXT, "Recurring payments")
    REWARD_POINTS_LINK = (By.LINK_TEXT, "Reward Points")
    RETURNS_LINK = (By.LINK_TEXT, "Returns")
    TRANSACTIONS_LINK = (By.LINK_TEXT, "Transactions")
    NEWSLETTER_LINK = (By.LINK_TEXT, "Newsletter")
    
    # Right column navigation
    RIGHT_COLUMN_LINKS = (By.CSS_SELECTOR, ".list-group a")
    
    # Success/Error messages
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".alert.alert-success")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".alert.alert-danger")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def is_account_page_loaded(self):
        """Check if account page is loaded"""
        return self.is_element_present(self.ACCOUNT_HEADING)
    
    def get_account_heading(self):
        """Get account page heading"""
        return self.get_text(self.ACCOUNT_HEADING)
    
    def click_logout(self):
        """Click logout link"""
        self.click_element(self.LOGOUT_LINK)
    
    def click_edit_account(self):
        """Click edit account link"""
        self.click_element(self.EDIT_ACCOUNT_LINK)
    
    def click_change_password(self):
        """Click change password link"""
        self.click_element(self.CHANGE_PASSWORD_LINK)
    
    def click_address_book(self):
        """Click address book link"""
        self.click_element(self.ADDRESS_BOOK_LINK)
    
    def click_wish_list(self):
        """Click wish list link"""
        self.click_element(self.WISH_LIST_LINK)
    
    def click_order_history(self):
        """Click order history link"""
        self.click_element(self.ORDER_HISTORY_LINK)
    
    def click_downloads(self):
        """Click downloads link"""
        self.click_element(self.DOWNLOADS_LINK)
    
    def click_recurring_payments(self):
        """Click recurring payments link"""
        self.click_element(self.RECURRING_PAYMENTS_LINK)
    
    def click_reward_points(self):
        """Click reward points link"""
        self.click_element(self.REWARD_POINTS_LINK)
    
    def click_returns(self):
        """Click returns link"""
        self.click_element(self.RETURNS_LINK)
    
    def click_transactions(self):
        """Click transactions link"""
        self.click_element(self.TRANSACTIONS_LINK)
    
    def click_newsletter(self):
        """Click newsletter link"""
        self.click_element(self.NEWSLETTER_LINK)
    
    def get_success_message(self):
        """Get success message"""
        if self.is_element_present(self.SUCCESS_MESSAGE):
            return self.get_text(self.SUCCESS_MESSAGE)
        return None
    
    def get_error_message(self):
        """Get error message"""
        if self.is_element_present(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return None
    
    def get_right_column_links_count(self):
        """Get count of right column links"""
        links = self.find_elements(self.RIGHT_COLUMN_LINKS)
        return len(links)
    
    def is_logged_in(self):
        """Check if user is logged in by checking for logout link"""
        return self.is_element_present(self.LOGOUT_LINK)