#!/bin/bash

# University Login Page - Test Runner Script
# This script helps run Selenium tests with various options

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Functions
print_header() {
    echo -e "${BLUE}=== $1 ===${NC}"
}

print_success() {
    echo -e "${GREEN}✓ $1${NC}"
}

print_error() {
    echo -e "${RED}✗ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠ $1${NC}"
}

check_python() {
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed"
        exit 1
    fi
    print_success "Python 3 is installed: $(python3 --version)"
}

check_npm() {
    if ! command -v npm &> /dev/null; then
        print_error "npm is not installed"
        exit 1
    fi
    print_success "npm is installed: $(npm --version)"
}

install_dependencies() {
    print_header "Installing Python Dependencies"
    pip install -r requirements.txt
    print_success "Python dependencies installed"
}

start_dev_server() {
    print_header "Starting Development Server"
    npm run dev > /dev/null 2>&1 &
    DEV_PID=$!
    print_success "Dev server started (PID: $DEV_PID)"
    sleep 3
}

run_tests() {
    local test_type=$1
    print_header "Running Tests"
    
    case $test_type in
        "all")
            pytest tests/test_login.py -v --html=tests/reports/report.html --self-contained-html
            ;;
        "fast")
            pytest tests/test_login.py -v --tb=short
            ;;
        "verbose")
            pytest tests/test_login.py -vv
            ;;
        "smoke")
            pytest tests/test_login.py -m smoke -v
            ;;
        "headless")
            # Note: Requires uncommenting headless option in test_login.py
            pytest tests/test_login.py -v
            ;;
        *)
            pytest tests/test_login.py -v
            ;;
    esac
}

cleanup() {
    print_header "Cleanup"
    if [ ! -z "$DEV_PID" ]; then
        kill $DEV_PID 2>/dev/null || true
        print_success "Dev server stopped"
    fi
}

# Main script
main() {
    local command=${1:-"all"}
    
    print_header "University Login Page - Selenium Test Runner"
    
    check_python
    check_npm
    
    case $command in
        "install")
            install_dependencies
            ;;
        "setup")
            install_dependencies
            ;;
        "test")
            install_dependencies
            start_dev_server
            run_tests "all"
            cleanup
            ;;
        "test:fast")
            run_tests "fast"
            ;;
        "test:verbose")
            run_tests "verbose"
            ;;
        "test:smoke")
            run_tests "smoke"
            ;;
        "dev")
            start_dev_server
            print_header "Waiting for input"
            print_warning "Press Ctrl+C to stop the dev server"
            wait
            ;;
        "help")
            echo "Usage: ./run_tests.sh [command]"
            echo ""
            echo "Commands:"
            echo "  install       - Install Python dependencies"
            echo "  setup         - Install dependencies"
            echo "  test          - Install deps, start dev server, run all tests"
            echo "  test:fast     - Run tests without verbose output"
            echo "  test:verbose  - Run tests with detailed output"
            echo "  test:smoke    - Run smoke tests only"
            echo "  dev           - Start development server only"
            echo "  help          - Show this help message"
            echo ""
            ;;
        *)
            echo "Unknown command: $command"
            echo "Use './run_tests.sh help' for usage information"
            exit 1
            ;;
    esac
}

# Handle script exit
trap cleanup EXIT

# Run main function
main "$@"
