"""
Home Page Test Cases
"""
import pytest
from pages.home_page import HomePage
from config.config import Config

class TestHomePage:
    """Test cases for Home Page"""
    
    @pytest.mark.smoke
    def test_home_page_title(self, driver):
        """Test home page title"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        title = home_page.get_page_title()
        assert "Your Store" in title, f"Expected 'Your Store' in title, but got: {title}"
    
    @pytest.mark.smoke
    def test_logo_is_displayed(self, driver):
        """Test logo is displayed on home page"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        assert home_page.is_logo_displayed(), "Logo is not displayed on home page"
    
    @pytest.mark.navigation
    def test_search_functionality(self, driver):
        """Test search functionality"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        search_term = "iPhone"
        home_page.search_product(search_term)
        
        # Verify search results page is loaded
        current_url = home_page.get_current_url()
        assert "search" in current_url, f"Search page not loaded. Current URL: {current_url}"
    
    @pytest.mark.regression
    def test_featured_products_displayed(self, driver):
        """Test featured products are displayed"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        products_count = home_page.get_featured_products_count()
        assert products_count > 0, "No featured products displayed on home page"
    
    @pytest.mark.navigation
    def test_my_account_dropdown(self, driver):
        """Test My Account dropdown functionality"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        home_page.click_my_account()
        # Add assertion to verify dropdown is opened
        # This would depend on the actual implementation
    
    @pytest.mark.smoke
    def test_slideshow_visibility(self, driver):
        """Test slideshow is visible"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        assert home_page.is_slideshow_visible(), "Slideshow is not visible on home page"
    
    @pytest.mark.navigation
    def test_desktops_menu_hover(self, driver):
        """Test hovering over Desktops menu"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        home_page.hover_over_desktops_menu()
        # Add assertion to verify submenu appears
        # This would depend on the actual implementation
    
    @pytest.mark.regression
    def test_footer_links_present(self, driver):
        """Test footer links are present"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        footer_links_count = home_page.get_footer_links_count()
        assert footer_links_count > 0, "No footer links found"
    
    @pytest.mark.navigation
    def test_cart_button_clickable(self, driver):
        """Test cart button is clickable"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        home_page.click_cart()
        # Add assertion to verify cart dropdown appears
        # This would depend on the actual implementation
    
    @pytest.mark.smoke
    def test_page_load_performance(self, driver):
        """Test page load performance"""
        import time
        
        home_page = HomePage(driver)
        start_time = time.time()
        home_page.navigate_to_home()
        load_time = time.time() - start_time
        
        assert load_time < 10, f"Page load time {load_time:.2f}s exceeds 10 seconds"
    
    @pytest.mark.regression
    def test_responsive_design(self, driver):
        """Test responsive design by changing window size"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        # Test mobile view
        driver.set_window_size(375, 667)
        assert home_page.is_logo_displayed(), "Logo not displayed in mobile view"
        
        # Test tablet view
        driver.set_window_size(768, 1024)
        assert home_page.is_logo_displayed(), "Logo not displayed in tablet view"
        
        # Test desktop view
        driver.set_window_size(1920, 1080)
        assert home_page.is_logo_displayed(), "Logo not displayed in desktop view"
    
    @pytest.mark.navigation
    def test_navigation_to_login_page(self, driver):
        """Test navigation to login page"""
        home_page = HomePage(driver)
        home_page.navigate_to_home()
        
        home_page.click_login()
        
        current_url = home_page.get_current_url()
        assert "login" in current_url, f"Login page not loaded. Current URL: {current_url}"