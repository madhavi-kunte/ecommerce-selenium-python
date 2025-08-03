"""
WebDriver Factory for creating browser instances
"""
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions
from config.config import Config

class DriverFactory:
    """Factory class for creating WebDriver instances"""
    
    @staticmethod
    def create_driver(browser_name=None):
        """
        Create and return WebDriver instance based on browser name
        
        Args:
            browser_name (str): Name of the browser (chrome, firefox, edge)
            
        Returns:
            WebDriver: Configured WebDriver instance
        """
        browser = browser_name or Config.BROWSER
        browser = browser.lower()
        
        if browser == 'chrome':
            return DriverFactory._create_chrome_driver()
        elif browser == 'firefox':
            return DriverFactory._create_firefox_driver()
        elif browser == 'edge':
            return DriverFactory._create_edge_driver()
        else:
            raise ValueError(f"Unsupported browser: {browser}")
    
    @staticmethod
    def _create_chrome_driver():
        """Create Chrome WebDriver with options"""
        options = ChromeOptions()
        
        if Config.HEADLESS:
            options.add_argument('--headless')
        
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        options.add_argument('--disable-extensions')
        options.add_argument('--disable-web-security')
        options.add_argument('--allow-running-insecure-content')
        
        service = ChromeService(ChromeDriverManager().install())
        return webdriver.Chrome(service=service, options=options)
    
    @staticmethod
    def _create_firefox_driver():
        """Create Firefox WebDriver with options"""
        options = FirefoxOptions()
        
        if Config.HEADLESS:
            options.add_argument('--headless')
        
        options.add_argument('--width=1920')
        options.add_argument('--height=1080')
        
        service = FirefoxService(GeckoDriverManager().install())
        return webdriver.Firefox(service=service, options=options)
    
    @staticmethod
    def _create_edge_driver():
        """Create Edge WebDriver with options"""
        options = EdgeOptions()
        
        if Config.HEADLESS:
            options.add_argument('--headless')
        
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--window-size=1920,1080')
        
        service = EdgeService(EdgeChromiumDriverManager().install())
        return webdriver.Edge(service=service, options=options)