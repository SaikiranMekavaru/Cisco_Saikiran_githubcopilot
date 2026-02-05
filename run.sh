#!/bin/bash

# Sales Analytics API - Setup and Run Script
# This script helps you quickly set up and run the project

set -e  # Exit on error

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Print colored message
print_msg() {
    echo -e "${2}${1}${NC}"
}

# Print header
print_header() {
    echo ""
    echo "========================================================================"
    print_msg "$1" "$BLUE"
    echo "========================================================================"
    echo ""
}

# Check if virtual environment exists
check_venv() {
    if [ ! -d "venv" ]; then
        print_msg "Virtual environment not found. Creating..." "$YELLOW"
        python3 -m venv venv
        print_msg "✅ Virtual environment created" "$GREEN"
    fi
}

# Activate virtual environment
activate_venv() {
    print_msg "Activating virtual environment..." "$YELLOW"
    source venv/bin/activate
}

# Install dependencies
install_deps() {
    print_header "Installing Dependencies"
    pip install -r requirements.txt
    print_msg "✅ Dependencies installed" "$GREEN"
}

# Run setup
setup() {
    print_header "Setting Up Sales Analytics API"
    check_venv
    activate_venv
    install_deps
    print_msg "✅ Setup complete!" "$GREEN"
    echo ""
    print_msg "You can now run:" "$BLUE"
    echo "  ./run.sh inefficient   - Run inefficient API"
    echo "  ./run.sh optimized     - Run optimized API"
    echo "  ./run.sh both          - Run both APIs"
    echo "  ./run.sh test          - Run unit tests"
    echo "  ./run.sh benchmark     - Run benchmarks"
}

# Run inefficient API
run_inefficient() {
    print_header "Running INEFFICIENT API on port 5000"
    activate_venv
    python app_inefficient.py
}

# Run optimized API
run_optimized() {
    print_header "Running OPTIMIZED API on port 5001"
    activate_venv
    python app_optimized.py
}

# Run both APIs in background
run_both() {
    print_header "Starting Both APIs"
    activate_venv
    
    # Start inefficient in background
    print_msg "Starting inefficient API on port 5000..." "$YELLOW"
    python app_inefficient.py > inefficient.log 2>&1 &
    INEFF_PID=$!
    echo $INEFF_PID > .inefficient.pid
    
    sleep 2
    
    # Start optimized in background
    print_msg "Starting optimized API on port 5001..." "$YELLOW"
    python app_optimized.py > optimized.log 2>&1 &
    OPT_PID=$!
    echo $OPT_PID > .optimized.pid
    
    sleep 2
    
    print_msg "✅ Both APIs are running!" "$GREEN"
    echo ""
    echo "Inefficient API: http://localhost:5000 (PID: $INEFF_PID)"
    echo "Optimized API:   http://localhost:5001 (PID: $OPT_PID)"
    echo ""
    print_msg "Logs:" "$BLUE"
    echo "  tail -f inefficient.log"
    echo "  tail -f optimized.log"
    echo ""
    print_msg "To stop:" "$BLUE"
    echo "  ./run.sh stop"
}

# Stop both APIs
stop_apis() {
    print_header "Stopping APIs"
    
    if [ -f .inefficient.pid ]; then
        INEFF_PID=$(cat .inefficient.pid)
        kill $INEFF_PID 2>/dev/null || true
        rm .inefficient.pid
        print_msg "✅ Stopped inefficient API" "$GREEN"
    fi
    
    if [ -f .optimized.pid ]; then
        OPT_PID=$(cat .optimized.pid)
        kill $OPT_PID 2>/dev/null || true
        rm .optimized.pid
        print_msg "✅ Stopped optimized API" "$GREEN"
    fi
    
    # Cleanup any remaining processes on ports
    lsof -ti:5000 | xargs kill -9 2>/dev/null || true
    lsof -ti:5001 | xargs kill -9 2>/dev/null || true
}

# Run tests
run_tests() {
    print_header "Running Unit Tests"
    activate_venv
    pytest test_api.py -v
}

# Run benchmarks
run_benchmark() {
    print_header "Running Benchmarks"
    
    # Check if APIs are running
    if ! curl -s http://localhost:5000/health > /dev/null 2>&1; then
        print_msg "⚠️  Inefficient API not running. Starting both APIs..." "$YELLOW"
        run_both
        sleep 3
    fi
    
    activate_venv
    python benchmark.py
    
    print_msg "" "$GREEN"
    print_msg "✅ Benchmark complete! Check:" "$GREEN"
    echo "  - benchmark_results.png"
    echo "  - benchmark_results.json"
}

# Quick test with curl
quick_test() {
    print_header "Quick API Test"
    
    API_URL="http://localhost:5000"
    
    if ! curl -s ${API_URL}/health > /dev/null 2>&1; then
        print_msg "⚠️  API not running on port 5000" "$RED"
        print_msg "Run: ./run.sh inefficient" "$YELLOW"
        exit 1
    fi
    
    print_msg "Testing API on ${API_URL}..." "$YELLOW"
    echo ""
    
    # Health check
    print_msg "1. Health Check:" "$BLUE"
    curl -s ${API_URL}/health | python3 -m json.tool
    echo ""
    
    # Get transactions
    print_msg "2. Get All Transactions:" "$BLUE"
    curl -s ${API_URL}/transactions | python3 -m json.tool | head -20
    echo ""
    
    # Total sales
    print_msg "3. Total Sales per Product:" "$BLUE"
    curl -s ${API_URL}/analytics/total-sales-per-product | python3 -m json.tool
    echo ""
    
    # Top customers
    print_msg "4. Top 5 Customers:" "$BLUE"
    curl -s "${API_URL}/analytics/top-customers?limit=5" | python3 -m json.tool
    echo ""
    
    print_msg "✅ Quick test complete!" "$GREEN"
}

# Show help
show_help() {
    print_header "Sales Analytics API - Helper Script"
    echo "Usage: ./run.sh [command]"
    echo ""
    echo "Commands:"
    echo "  setup          - Set up virtual environment and install dependencies"
    echo "  inefficient    - Run the inefficient API on port 5000"
    echo "  optimized      - Run the optimized API on port 5001"
    echo "  both           - Run both APIs in background"
    echo "  stop           - Stop both APIs"
    echo "  test           - Run unit tests"
    echo "  benchmark      - Run performance benchmarks (needs both APIs running)"
    echo "  quick-test     - Quick API test with curl"
    echo "  clean          - Clean up generated files"
    echo "  help           - Show this help message"
    echo ""
    echo "Examples:"
    echo "  ./run.sh setup                    # First time setup"
    echo "  ./run.sh both                     # Run both APIs"
    echo "  ./run.sh benchmark                # Run benchmarks"
    echo "  ./run.sh stop                     # Stop all"
    echo ""
}

# Clean up
clean() {
    print_header "Cleaning Up"
    stop_apis
    rm -f *.log
    rm -f .*.pid
    rm -f benchmark_results.png
    rm -f benchmark_results.json
    rm -rf __pycache__
    rm -rf .pytest_cache
    rm -rf htmlcov
    rm -f .coverage
    print_msg "✅ Cleanup complete!" "$GREEN"
}

# Main script logic
case "${1:-help}" in
    setup)
        setup
        ;;
    inefficient)
        run_inefficient
        ;;
    optimized)
        run_optimized
        ;;
    both)
        run_both
        ;;
    stop)
        stop_apis
        ;;
    test)
        run_tests
        ;;
    benchmark)
        run_benchmark
        ;;
    quick-test)
        quick_test
        ;;
    clean)
        clean
        ;;
    help|*)
        show_help
        ;;
esac
