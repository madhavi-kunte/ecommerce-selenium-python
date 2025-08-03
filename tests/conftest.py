
"""
Pytest configuration and fixtures
"""
import pytest
import os
from datetime import datetime
from utils.driver_factory import DriverFactory
from config.config import Config

@pytest.fixture(scope="session")
def setup_reports_directory():
    """Setup reports directory"""
    if not os.path.exists(Config.REPORTS_DIR):
        os.makedirs(Config.REPORTS_DIR)
    if not os.path.exists(Config.SCREENSHOTS_DIR):
        os.makedirs(Config.SCREENSHOTS_DIR)

@pytest.fixture(scope="function")
def driver(setup_reports_directory):
    """WebDriver fixture"""
    driver = DriverFactory.create_driver()
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    driver.maximize_window()
    
    yield driver
    
    driver.quit()

@pytest.fixture(scope="function")
def chrome_driver(setup_reports_directory):
    """Chrome WebDriver fixture"""
    driver = DriverFactory.create_driver('chrome')
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    driver.maximize_window()
    
    yield driver
    
    driver.quit()

@pytest.fixture(scope="function")
def firefox_driver(setup_reports_directory):
    """Firefox WebDriver fixture"""
    driver = DriverFactory.create_driver('firefox')
    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    driver.maximize_window()
    
    yield driver
    
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Pytest hook to capture screenshots on failure"""
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        if Config.SCREENSHOT_ON_FAILURE:
            driver = None
            # Get driver from fixture
            if hasattr(item, 'funcargs'):
                for fixture_name in ['driver', 'chrome_driver', 'firefox_driver']:
                    if fixture_name in item.funcargs:
                        driver = item.funcargs[fixture_name]
                        break
            
            if driver:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                screenshot_name = f"{item.name}_{timestamp}.png"
                screenshot_path = os.path.join(Config.SCREENSHOTS_DIR, screenshot_name)
                driver.save_screenshot(screenshot_path)
                print(f"Screenshot saved: {screenshot_path}")

def pytest_configure(config):
    """Configure pytest"""
    # Add custom markers
    config.addinivalue_line("markers", "smoke: mark test as smoke test")
    config.addinivalue_line("markers", "regression: mark test as regression test")
    config.addinivalue_line("markers", "login: mark test as login related")
    config.addinivalue_line("markers", "search: mark test as search related")
    config.addinivalue_line("markers", "navigation: mark test as navigation related")

@pytest.fixture(scope="session", autouse=True)
def test_environment_setup():
    """Setup test environment"""
    print("\n" + "="*50)
    print("STARTING TEST EXECUTION")
    print("="*50)
    print(f"Browser: {Config.BROWSER}")
    print(f"Base URL: {Config.BASE_URL}")
    print(f"Headless: {Config.HEADLESS}")
    print(f"Reports Directory: {Config.REPORTS_DIR}")
    print("="*50)
    
    yield
    
    print("\n" + "="*50)
    print("TEST EXECUTION COMPLETED")
    print("="*50)