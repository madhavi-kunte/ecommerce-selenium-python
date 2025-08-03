"""
Home Page Object Model
"""
from selenium.webdriver.common.by import By
from utils.base_page import BasePage

class HomePage(BasePage):
    """Home page object model"""
    
    # Locators
    LOGO = (By.CSS_SELECTOR, "#logo img")
    SEARCH_BOX = (By.NAME, "search")
    SEARCH_BUTTON = (By.CSS_SELECTOR, ".btn.btn-default.btn-lg")
    CART_BUTTON = (By.ID, "cart")
    MY_ACCOUNT_DROPDOWN = (By.XPATH, "//a[@title='My Account']")
    LOGIN_LINK = (By.LINK_TEXT, "Login")
    REGISTER_LINK = (By.LINK_TEXT, "Register")
    FEATURED_PRODUCTS = (By.CSS_SELECTOR, ".product-thumb")
    CURRENCY_DROPDOWN = (By.CSS_SELECTOR, ".btn.btn-link.dropdown-toggle")
    SLIDESHOW = (By.ID, "slideshow0")
    FOOTER_LINKS = (By.CSS_SELECTOR, "footer a")
    
    # Navigation menu
    DESKTOPS_MENU = (By.LINK_TEXT, "Desktops")
    LAPTOPS_MENU = (By.LINK_TEXT, "Laptops & Notebooks")
    COMPONENTS_MENU = (By.LINK_TEXT, "Components")
    TABLETS_MENU = (By.LINK_TEXT, "Tablets")
    SOFTWARE_MENU = (By.LINK_TEXT, "Software")
    PHONES_MENU = (By.LINK_TEXT, "Phones & PDAs")
    CAMERAS_MENU = (By.LINK_TEXT, "Cameras")
    MP3_PLAYERS_MENU = (By.LINK_TEXT, "MP3 Players")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def navigate_to_home(self):
        """Navigate to home page"""
        self.open_url("https://demo.opencart.com/")
    
    def click_logo(self):
        """Click on the logo"""
        self.click_element(self.LOGO)
    
    def search_product(self, product_name):
        """Search for a product"""
        self.send_keys(self.SEARCH_BOX, product_name)
        self.click_element(self.SEARCH_BUTTON)
    
    def click_my_account(self):
        """Click on My Account dropdown"""
        self.click_element(self.MY_ACCOUNT_DROPDOWN)
    
    def click_login(self):
        """Click on Login link"""
        self.click_my_account()
        self.click_element(self.LOGIN_LINK)
    
    def click_register(self):
        """Click on Register link"""
        self.click_my_account()
        self.click_element(self.REGISTER_LINK)
    
    def get_featured_products_count(self):
        """Get count of featured products"""
        products = self.find_elements(self.FEATURED_PRODUCTS)
        return len(products)
    
    def click_cart(self):
        """Click on cart button"""
        self.click_element(self.CART_BUTTON)
    
    def hover_over_desktops_menu(self):
        """Hover over Desktops menu"""
        self.hover_over_element(self.DESKTOPS_MENU)
    
    def click_desktops_menu(self):
        """Click on Desktops menu"""
        self.click_element(self.DESKTOPS_MENU)
    
    def is_slideshow_visible(self):
        """Check if slideshow is visible"""
        return self.is_element_visible(self.SLIDESHOW)
    
    def get_page_title(self):
        """Get page title"""
        return self.get_title()
    
    def is_logo_displayed(self):
        """Check if logo is displayed"""
        return self.is_element_visible(self.LOGO)
    
    def get_footer_links_count(self):
        """Get count of footer links"""
        links = self.find_elements(self.FOOTER_LINKS)
        return len(links)