"""
Base Page class containing common methods for all page objects
"""
import os
import time
from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from config.config import Config

class BasePage:
    """Base class for all page objects"""
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)
        self.actions = ActionChains(driver)
    
    def open_url(self, url):
        """Navigate to the specified URL"""
        self.driver.get(url)
    
    def get_title(self):
        """Get the page title"""
        return self.driver.title
    
    def get_current_url(self):
        """Get the current URL"""
        return self.driver.current_url
    
    def find_element(self, locator):
        """Find element with explicit wait"""
        try:
            return self.wait.until(EC.presence_of_element_located(locator))
        except TimeoutException:
            raise NoSuchElementException(f"Element not found: {locator}")
    
    def find_elements(self, locator):
        """Find multiple elements"""
        return self.driver.find_elements(*locator)
    
    def click_element(self, locator):
        """Click on element with explicit wait"""
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
    
    def send_keys(self, locator, text):
        """Send keys to element"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator):
        """Get text from element"""
        element = self.find_element(locator)
        return element.text
    
    def get_attribute(self, locator, attribute):
        """Get attribute value from element"""
        element = self.find_element(locator)
        return element.get_attribute(attribute)
    
    def is_element_present(self, locator):
        """Check if element is present"""
        try:
            self.find_element(locator)
            return True
        except NoSuchElementException:
            return False
    
    def is_element_visible(self, locator):
        """Check if element is visible"""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            return False
    
    def wait_for_element_to_be_clickable(self, locator):
        """Wait for element to be clickable"""
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def wait_for_text_to_be_present(self, locator, text):
        """Wait for specific text to be present in element"""
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))
    
    def select_dropdown_by_text(self, locator, text):
        """Select dropdown option by visible text"""
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_visible_text(text)
    
    def select_dropdown_by_value(self, locator, value):
        """Select dropdown option by value"""
        element = self.find_element(locator)
        select = Select(element)
        select.select_by_value(value)
    
    def hover_over_element(self, locator):
        """Hover over element"""
        element = self.find_element(locator)
        self.actions.move_to_element(element).perform()
    
    def double_click_element(self, locator):
        """Double click on element"""
        element = self.find_element(locator)
        self.actions.double_click(element).perform()
    
    def right_click_element(self, locator):
        """Right click on element"""
        element = self.find_element(locator)
        self.actions.context_click(element).perform()
    
    def scroll_to_element(self, locator):
        """Scroll to element"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
    
    def switch_to_frame(self, frame_locator):
        """Switch to iframe"""
        frame = self.find_element(frame_locator)
        self.driver.switch_to.frame(frame)
    
    def switch_to_default_content(self):
        """Switch back to default content"""
        self.driver.switch_to.default_content()
    
    def switch_to_window(self, window_handle):
        """Switch to specific window"""
        self.driver.switch_to.window(window_handle)
    
    def get_window_handles(self):
        """Get all window handles"""
        return self.driver.window_handles
    
    def take_screenshot(self, filename=None):
        """Take screenshot"""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
        
        screenshots_dir = Config.SCREENSHOTS_DIR
        if not os.path.exists(screenshots_dir):
            os.makedirs(screenshots_dir)
        
        filepath = os.path.join(screenshots_dir, filename)
        self.driver.save_screenshot(filepath)
        return filepath
    
    def execute_javascript(self, script, *args):
        """Execute JavaScript"""
        return self.driver.execute_script(script, *args)
    
    def refresh_page(self):
        """Refresh the current page"""
        self.driver.refresh()
    
    def navigate_back(self):
        """Navigate back"""
        self.driver.back()
    
    def navigate_forward(self):
        """Navigate forward"""
        self.driver.forward()
    
    def wait(self, seconds):
        """Wait for specified seconds"""
        time.sleep(seconds)