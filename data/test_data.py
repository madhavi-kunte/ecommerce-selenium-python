"""
Test Data Management
"""

class TestData:
    """Test data constants and methods"""
    
    # User credentials
    VALID_USERS = {
        "user1": {
            "email": "test1@example.com",
            "password": "password123",
            "first_name": "John",
            "last_name": "Doe"
        },
        "user2": {
            "email": "test2@example.com",
            "password": "password456",
            "first_name": "Jane",
            "last_name": "Smith"
        }
    }
    
    INVALID_USERS = {
        "invalid_email": {
            "email": "invalid-email",
            "password": "password123"
        },
        "empty_credentials": {
            "email": "",
            "password": ""
        },
        "wrong_password": {
            "email": "test@example.com",
            "password": "wrongpassword"
        }
    }
    
    # Search terms
    SEARCH_TERMS = {
        "valid": ["iPhone", "MacBook", "Canon", "Samsung"],
        "invalid": ["xyz123", "nonexistent", ""],
        "special_chars": ["@#$%", "test@123", "product-name"]
    }
    
    # Product data
    PRODUCTS = {
        "iphone": {
            "name": "iPhone",
            "category": "Phones & PDAs",
            "price_range": (400, 800)
        },
        "macbook": {
            "name": "MacBook",
            "category": "Laptops & Notebooks",
            "price_range": (500, 2000)
        }
    }
    
    # Form data
    REGISTRATION_DATA = {
        "valid": {
            "first_name": "Test",
            "last_name": "User",
            "email": "testuser@example.com",
            "telephone": "1234567890",
            "password": "password123",
            "confirm_password": "password123"
        },
        "invalid_email": {
            "first_name": "Test",
            "last_name": "User",
            "email": "invalid-email",
            "telephone": "1234567890",
            "password": "password123",
            "confirm_password": "password123"
        },
        "password_mismatch": {
            "first_name": "Test",
            "last_name": "User",
            "email": "testuser@example.com",
            "telephone": "1234567890",
            "password": "password123",
            "confirm_password": "different123"
        }
    }
    
    # URLs
    URLS = {
        "home": "https://demo.opencart.com/",
        "login": "https://demo.opencart.com/index.php?route=account/login",
        "register": "https://demo.opencart.com/index.php?route=account/register",
        "account": "https://demo.opencart.com/index.php?route=account/account",
        "cart": "https://demo.opencart.com/index.php?route=checkout/cart",
        "checkout": "https://demo.opencart.com/index.php?route=checkout/checkout"
    }
    
    # Expected messages
    MESSAGES = {
        "login_success": "My Account",
        "login_error": "Warning: No match for E-Mail Address and/or Password.",
        "registration_success": "Your Account Has Been Created!",
        "logout_success": "Account Logout"
    }
    
    # Browser configurations
    BROWSERS = ["chrome", "firefox", "edge"]
    
    # Test environment data
    ENVIRONMENTS = {
        "dev": {
            "base_url": "https://dev.opencart.com",
            "api_url": "https://api-dev.opencart.com"
        },
        "staging": {
            "base_url": "https://staging.opencart.com",
            "api_url": "https://api-staging.opencart.com"
        },
        "prod": {
            "base_url": "https://demo.opencart.com",
            "api_url": "https://api.opencart.com"
        }
    }
    
    @staticmethod
    def get_user_data(user_type, user_key=None):
        """Get user data by type and key"""
        if user_type == "valid":
            return TestData.VALID_USERS.get(user_key, TestData.VALID_USERS["user1"])
        elif user_type == "invalid":
            return TestData.INVALID_USERS.get(user_key, TestData.INVALID_USERS["invalid_email"])
        return None
    
    @staticmethod
    def get_search_terms(term_type):
        """Get search terms by type"""
        return TestData.SEARCH_TERMS.get(term_type, [])
    
    @staticmethod
    def get_registration_data(data_type):
        """Get registration data by type"""
        return TestData.REGISTRATION_DATA.get(data_type, TestData.REGISTRATION_DATA["valid"])
    
    @staticmethod
    def get_url(page):
        """Get URL for specific page"""
        return TestData.URLS.get(page, TestData.URLS["home"])
    
    @staticmethod
    def get_expected_message(message_type):
        """Get expected message by type"""
        return TestData.MESSAGES.get(message_type, "")