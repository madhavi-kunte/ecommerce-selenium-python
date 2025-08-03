# Selenium Python TestNG Framework with Page Object Model

A comprehensive test automation framework built with Python, Selenium WebDriver, and Pytest (TestNG-style) following the Page Object Model design pattern.

## 🚀 Features

- **Page Object Model (POM)** - Clean separation of test logic and page elements
- **TestNG-style Test Execution** - Organized test suites with markers and parallel execution
- **Multi-browser Support** - Chrome, Firefox, and Edge browsers
- **Configurable Environment** - Easy configuration through environment variables
- **Comprehensive Reporting** - HTML reports with screenshots on failure
- **Parallel Test Execution** - Run tests in parallel for faster execution
- **Data-driven Testing** - Centralized test data management
- **Logging** - Detailed logging for debugging and analysis
- **Database Integration** - Optional database helper for test data management

## 📁 Project Structure

```
selenium-python-testng-pom/
├── config/
│   └── config.py                 # Configuration settings
├── data/
│   └── test_data.py              # Test data management
├── pages/
│   ├── home_page.py              # Home page object model
│   ├── login_page.py             # Login page object model
│   └── account_page.py           # Account page object model
├── tests/
│   ├── conftest.py               # Pytest fixtures and configuration
│   ├── test_home_page.py         # Home page test cases
│   ├── test_login_page.py        # Login page test cases
│   ├── test_account_page.py      # Account page test cases
│   └── test_suite_runner.py      # TestNG-style test runner
├── utils/
│   ├── base_page.py              # Base page with common methods
│   ├── driver_factory.py         # WebDriver factory
│   ├── logger.py                 # Logging utility
│   └── database_helper.py        # Database helper (optional)
├── reports/                      # Test reports directory
├── screenshots/                  # Screenshots directory
├── .env                          # Environment variables
├── requirements.txt              # Python dependencies
├── pytest.ini                   # Pytest configuration
└── README.md                     # This file
```

## 🛠️ Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   - Copy `.env` file and modify as needed
   - Set browser preferences, URLs, and credentials

3. **Verify installation:**
   ```bash
   python -c "import selenium; print('Selenium installed successfully')"
   ```

## 🎯 Running Tests

### Basic Test Execution

```bash
# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_login_page.py -v

# Run tests with HTML report
pytest tests/ --html=reports/report.html --self-contained-html
```

### TestNG-style Test Execution

```bash
# Run smoke tests
python tests/test_suite_runner.py smoke

# Run regression tests
python tests/test_suite_runner.py regression

# Run login-specific tests
python tests/test_suite_runner.py login

# Run all tests
python tests/test_suite_runner.py all

# Run tests in parallel (2 workers)
python tests/test_suite_runner.py parallel 2

# Run specific test file
python tests/test_suite_runner.py file:test_login_page.py

# Run tests on specific browser
python tests/test_suite_runner.py browser:firefox
```

### Test Markers

```bash
# Run only smoke tests
pytest -m smoke

# Run only regression tests
pytest -m regression

# Run tests excluding slow tests
pytest -m "not slow"

# Run login and navigation tests
pytest -m "login or navigation"
```

### Parallel Execution

```bash
# Run tests in parallel with 4 workers
pytest tests/ -n 4

# Run specific marker tests in parallel
pytest -m smoke -n 2
```

## 🔧 Configuration

### Environment Variables (.env)

```env
# Browser Configuration
BROWSER=chrome
HEADLESS=false
IMPLICIT_WAIT=10
EXPLICIT_WAIT=20

# Application URLs
BASE_URL=https://demo.opencart.com
ADMIN_URL=https://demo.opencart.com/admin

# Test Credentials
VALID_EMAIL=test@example.com
VALID_PASSWORD=password123

# Reporting
SCREENSHOT_ON_FAILURE=true
REPORTS_DIR=reports
SCREENSHOTS_DIR=screenshots
```

### Browser Configuration

The framework supports multiple browsers:
- **Chrome** (default)
- **Firefox**
- **Edge**

Set the `BROWSER` environment variable or use the browser-specific test runner.

## 📊 Test Reporting

### HTML Reports

The framework generates comprehensive HTML reports with:
- Test execution summary
- Pass/fail status for each test
- Screenshots on failure
- Execution time
- Error details

### Screenshots

Automatic screenshot capture on test failure:
- Stored in `screenshots/` directory
- Named with test name and timestamp
- Embedded in HTML reports

### Logging

Detailed logging with:
- Console output for real-time monitoring
- File logging for detailed analysis
- Different log levels (DEBUG, INFO, WARNING, ERROR)

## 🏗️ Page Object Model Structure

### Base Page

```python
from utils.base_page import BasePage

class MyPage(BasePage):
    # Locators
    ELEMENT_LOCATOR = (By.ID, "element-id")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def perform_action(self):
        self.click_element(self.ELEMENT_LOCATOR)
```

### Test Structure

```python
import pytest
from pages.my_page import MyPage

class TestMyPage:
    @pytest.mark.smoke
    def test_functionality(self, driver):
        page = MyPage(driver)
        page.perform_action()
        assert page.is_element_visible(page.ELEMENT_LOCATOR)
```

## 🎨 Test Categories

### Test Markers

- `@pytest.mark.smoke` - Critical functionality tests
- `@pytest.mark.regression` - Full regression test suite
- `@pytest.mark.login` - Authentication-related tests
- `@pytest.mark.search` - Search functionality tests
- `@pytest.mark.navigation` - Navigation and UI tests

### Test Data Management

Centralized test data in `data/test_data.py`:

```python
from data.test_data import TestData

# Get user credentials
user_data = TestData.get_user_data("valid", "user1")
email = user_data["email"]
password = user_data["password"]

# Get URLs
login_url = TestData.get_url("login")
```

## 🔍 Advanced Features

### Database Integration

Optional database helper for test data management:

```python
from utils.database_helper import DatabaseHelper

with DatabaseHelper() as db:
    user = db.get_user("test@example.com")
    db.insert_test_result("test_name", "PASSED", 2.5)
```

### Custom Assertions

Extended assertion methods in base page:

```python
# Wait for element to be visible
assert page.is_element_visible(locator)

# Wait for text to be present
assert page.wait_for_text_to_be_present(locator, "Expected Text")

# Custom screenshot on assertion failure
if not condition:
    page.take_screenshot("assertion_failure")
    assert False, "Custom assertion failed"
```

### Cross-browser Testing

```python
# Run same test on multiple browsers
@pytest.mark.parametrize("browser", ["chrome", "firefox", "edge"])
def test_cross_browser(browser):
    driver = DriverFactory.create_driver(browser)
    # Test implementation
```

## 🚀 Best Practices

### Test Organization

1. **One test class per page** - Keep tests organized by functionality
2. **Descriptive test names** - Use clear, descriptive test method names
3. **Test independence** - Each test should be independent and reusable
4. **Setup and teardown** - Use fixtures for common setup/teardown operations

### Page Object Design

1. **Single responsibility** - Each page object represents one page/component
2. **Encapsulation** - Hide implementation details, expose only necessary methods
3. **Reusability** - Create reusable methods for common operations
4. **Maintainability** - Keep locators and methods organized and documented

### Error Handling

1. **Explicit waits** - Use WebDriverWait instead of implicit waits
2. **Exception handling** - Handle expected exceptions gracefully
3. **Screenshot on failure** - Automatic screenshot capture for debugging
4. **Detailed logging** - Log important actions and assertions

## 📈 Continuous Integration

### GitHub Actions Example

```yaml
name: Selenium Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        python tests/test_suite_runner.py smoke
    
    - name: Upload test reports
      uses: actions/upload-artifact@v2
      with:
        name: test-reports
        path: reports/
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Troubleshooting

### Common Issues

1. **WebDriver not found**
   - Solution: The framework uses WebDriverManager to automatically download drivers

2. **Element not found**
   - Solution: Check locators and increase explicit wait time

3. **Tests failing in headless mode**
   - Solution: Some elements might not be visible in headless mode, adjust test logic

4. **Parallel execution issues**
   - Solution: Ensure tests are independent and don't share state

### Support

For issues and questions:
1. Check the troubleshooting section
2. Review test logs and screenshots
3. Create an issue with detailed information

---

**Happy Testing! 🎉**