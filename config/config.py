"""
Configuration settings for the test automation framework
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Browser settings
    BROWSER = os.getenv('BROWSER', 'chrome')
    HEADLESS = os.getenv('HEADLESS', 'false').lower() == 'true'
    IMPLICIT_WAIT = int(os.getenv('IMPLICIT_WAIT', '10'))
    EXPLICIT_WAIT = int(os.getenv('EXPLICIT_WAIT', '20'))
    
    # Application URLs
    BASE_URL = os.getenv('BASE_URL', 'https://demo.opencart.com')
    ADMIN_URL = os.getenv('ADMIN_URL', 'https://demo.opencart.com/admin')
    
    # Test data
    VALID_EMAIL = os.getenv('VALID_EMAIL', 'test@example.com')
    VALID_PASSWORD = os.getenv('VALID_PASSWORD', 'password123')
    
    # Reporting
    SCREENSHOT_ON_FAILURE = os.getenv('SCREENSHOT_ON_FAILURE', 'true').lower() == 'true'
    REPORTS_DIR = os.getenv('REPORTS_DIR', 'reports')
    SCREENSHOTS_DIR = os.getenv('SCREENSHOTS_DIR', 'screenshots')
    
    # Database (if needed)
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    DB_NAME = os.getenv('DB_NAME', 'test_db')