"""
Test Suite Runner - TestNG style test execution
"""
import pytest
import sys
import os
from datetime import datetime

class TestSuiteRunner:
    """TestNG style test suite runner"""
    
    def __init__(self):
        self.test_results = {}
        self.start_time = None
        self.end_time = None
    
    def run_smoke_tests(self):
        """Run smoke tests"""
        print("\n" + "="*60)
        print("RUNNING SMOKE TEST SUITE")
        print("="*60)
        
        args = [
            "-v",
            "-m", "smoke",
            "--html=reports/smoke_test_report.html",
            "--self-contained-html",
            "tests/"
        ]
        
        return pytest.main(args)
    
    def run_regression_tests(self):
        """Run regression tests"""
        print("\n" + "="*60)
        print("RUNNING REGRESSION TEST SUITE")
        print("="*60)
        
        args = [
            "-v",
            "-m", "regression",
            "--html=reports/regression_test_report.html",
            "--self-contained-html",
            "tests/"
        ]
        
        return pytest.main(args)
    
    def run_login_tests(self):
        """Run login specific tests"""
        print("\n" + "="*60)
        print("RUNNING LOGIN TEST SUITE")
        print("="*60)
        
        args = [
            "-v",
            "-m", "login",
            "--html=reports/login_test_report.html",
            "--self-contained-html",
            "tests/"
        ]
        
        return pytest.main(args)
    
    def run_all_tests(self):
        """Run all tests"""
        print("\n" + "="*60)
        print("RUNNING COMPLETE TEST SUITE")
        print("="*60)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        args = [
            "-v",
            "--html=reports/complete_test_report_{}.html".format(timestamp),
            "--self-contained-html",
            "--tb=short",
            "tests/"
        ]
        
        return pytest.main(args)
    
    def run_parallel_tests(self, num_workers=2):
        """Run tests in parallel"""
        print("\n" + "="*60)
        print(f"RUNNING TESTS IN PARALLEL ({num_workers} workers)")
        print("="*60)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        args = [
            "-v",
            "-n", str(num_workers),
            "--html=reports/parallel_test_report_{}.html".format(timestamp),
            "--self-contained-html",
            "tests/"
        ]
        
        return pytest.main(args)
    
    def run_specific_test_file(self, test_file):
        """Run specific test file"""
        print("\n" + "="*60)
        print(f"RUNNING SPECIFIC TEST FILE: {test_file}")
        print("="*60)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        args = [
            "-v",
            "--html=reports/{}_report_{}.html".format(
                test_file.replace('.py', '').replace('test_', ''),
                timestamp
            ),
            "--self-contained-html",
            f"tests/{test_file}"
        ]
        
        return pytest.main(args)
    
    def run_tests_by_browser(self, browser):
        """Run tests on specific browser"""
        print("\n" + "="*60)
        print(f"RUNNING TESTS ON {browser.upper()} BROWSER")
        print("="*60)
        
        # Set environment variable for browser
        os.environ['BROWSER'] = browser
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        args = [
            "-v",
            "--html=reports/{}_browser_test_report_{}.html".format(browser, timestamp),
            "--self-contained-html",
            "tests/"
        ]
        
        return pytest.main(args)

def main():
    """Main function to run test suites"""
    runner = TestSuiteRunner()
    
    if len(sys.argv) < 2:
        print("Usage: python test_suite_runner.py [smoke|regression|login|all|parallel|file:<filename>|browser:<browser_name>]")
        sys.exit(1)
    
    suite_type = sys.argv[1].lower()
    
    if suite_type == "smoke":
        exit_code = runner.run_smoke_tests()
    elif suite_type == "regression":
        exit_code = runner.run_regression_tests()
    elif suite_type == "login":
        exit_code = runner.run_login_tests()
    elif suite_type == "all":
        exit_code = runner.run_all_tests()
    elif suite_type == "parallel":
        workers = int(sys.argv[2]) if len(sys.argv) > 2 else 2
        exit_code = runner.run_parallel_tests(workers)
    elif suite_type.startswith("file:"):
        test_file = suite_type.split(":")[1]
        exit_code = runner.run_specific_test_file(test_file)
    elif suite_type.startswith("browser:"):
        browser = suite_type.split(":")[1]
        exit_code = runner.run_tests_by_browser(browser)
    else:
        print(f"Unknown suite type: {suite_type}")
        sys.exit(1)
    
    sys.exit(exit_code)

if __name__ == "__main__":
    main()