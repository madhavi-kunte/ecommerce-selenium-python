"""
Main test runner script
"""
import sys
import os
import argparse
from tests.test_suite_runner import TestSuiteRunner

def main():
    """Main function to run tests with command line arguments"""
    parser = argparse.ArgumentParser(description='Selenium Test Automation Framework')
    
    parser.add_argument(
        '--suite', 
        choices=['smoke', 'regression', 'login', 'all', 'parallel'],
        default='smoke',
        help='Test suite to run (default: smoke)'
    )
    
    parser.add_argument(
        '--browser',
        choices=['chrome', 'firefox', 'edge'],
        default='chrome',
        help='Browser to run tests on (default: chrome)'
    )
    
    parser.add_argument(
        '--headless',
        action='store_true',
        help='Run tests in headless mode'
    )
    
    parser.add_argument(
        '--parallel',
        type=int,
        default=1,
        help='Number of parallel workers (default: 1)'
    )
    
    parser.add_argument(
        '--file',
        help='Specific test file to run'
    )
    
    parser.add_argument(
        '--markers',
        help='Pytest markers to run (e.g., "smoke and not slow")'
    )
    
    args = parser.parse_args()
    
    # Set environment variables based on arguments
    os.environ['BROWSER'] = args.browser
    if args.headless:
        os.environ['HEADLESS'] = 'true'
    
    runner = TestSuiteRunner()
    
    print(f"\n{'='*60}")
    print(f"SELENIUM TEST AUTOMATION FRAMEWORK")
    print(f"{'='*60}")
    print(f"Suite: {args.suite}")
    print(f"Browser: {args.browser}")
    print(f"Headless: {args.headless}")
    if args.parallel > 1:
        print(f"Parallel Workers: {args.parallel}")
    print(f"{'='*60}\n")
    
    # Run tests based on arguments
    if args.file:
        exit_code = runner.run_specific_test_file(args.file)
    elif args.suite == 'smoke':
        exit_code = runner.run_smoke_tests()
    elif args.suite == 'regression':
        exit_code = runner.run_regression_tests()
    elif args.suite == 'login':
        exit_code = runner.run_login_tests()
    elif args.suite == 'parallel':
        exit_code = runner.run_parallel_tests(args.parallel)
    else:
        exit_code = runner.run_all_tests()
    
    print(f"\n{'='*60}")
    print(f"TEST EXECUTION COMPLETED")
    print(f"Exit Code: {exit_code}")
    print(f"{'='*60}")
    
    sys.exit(exit_code)

if __name__ == "__main__":
    main()