#!/bin/bash

# Wordle AI Bot Deployment Script
# Usage: ./deploy.sh [option]
# Options: local, docker, test, demo, benchmark, clean

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to check prerequisites
check_prerequisites() {
    print_status "Checking prerequisites..."
    
    # Check Python
    if ! command -v python3 &> /dev/null; then
        print_error "Python 3 is not installed"
        exit 1
    fi
    
    python_version=$(python3 --version | cut -d' ' -f2)
    print_status "Python version: $python_version"
    
    # Check pip
    if ! command -v pip3 &> /dev/null; then
        print_error "pip3 is not installed"
        exit 1
    fi
    
    print_success "Prerequisites check passed"
}

# Function for local deployment
deploy_local() {
    print_status "Starting local deployment..."
    
    check_prerequisites
    
    # Install dependencies
    print_status "Installing dependencies..."
    pip3 install requests
    
    # Run validation
    print_status "Running validation..."
    python3 quick_validation.py
    
    # Run tests
    print_status "Running tests..."
    python3 run_all_tests.py
    
    # Final check
    print_status "Running final check..."
    python3 final_check.py
    
    print_success "Local deployment completed successfully!"
    print_status "You can now run: python3 main.py"
}

# Function for Docker deployment
deploy_docker() {
    print_status "Starting Docker deployment..."
    
    # Check Docker
    if ! command -v docker &> /dev/null; then
        print_error "Docker is not installed"
        exit 1
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        print_error "Docker Compose is not installed"
        exit 1
    fi
    
    # Build image
    print_status "Building Docker image..."
    docker build -t wordle-ai-bot:latest .
    
    # Run validation in container
    print_status "Running validation in container..."
    docker run --rm wordle-ai-bot:latest python quick_validation.py
    
    # Run tests in container
    print_status "Running tests in container..."
    docker run --rm wordle-ai-bot:latest python run_all_tests.py
    
    print_success "Docker deployment completed successfully!"
    print_status "You can now run: docker run -it wordle-ai-bot:latest"
}

# Function to run tests
run_tests() {
    print_status "Running comprehensive test suite..."
    
    check_prerequisites
    
    # Install dependencies
    pip3 install requests
    
    # Run all tests
    python3 tests/test_core.py
    python3 tests/test_integration_mcp.py
    python3 run_all_tests.py
    python3 final_check.py
    
    print_success "All tests completed!"
}

# Function to run demo
run_demo() {
    print_status "Running demonstration..."
    
    check_prerequisites
    
    # Install dependencies
    pip3 install requests
    
    # Run validation first
    python3 quick_validation.py
    
    # Run demo
    python3 demo.py
    
    print_success "Demo completed!"
}

# Function to run benchmark
run_benchmark() {
    print_status "Running performance benchmark..."
    
    if command -v docker &> /dev/null; then
        print_status "Using Docker for benchmark..."
        docker-compose --profile benchmark up --build wordle-ai-benchmark
    else
        print_status "Using local Python for benchmark..."
        check_prerequisites
        pip3 install requests
        
        python3 -c "
import time
from src.game.game_manager import GameManager

print('🚀 Starting performance benchmark...')
manager = GameManager()
test_words = ['WORLD', 'GAMES', 'TESTS', 'HELLO', 'HOUSE', 'BRAIN', 'CHAIR', 'DREAM', 'FLAME', 'GRAPE']

total_time = 0
total_games = 0
wins = 0

for word in test_words:
    print(f'Testing word: {word}')
    start = time.time()
    session = manager.play_word_game(word, show_progress=False)
    end = time.time()
    
    total_time += (end - start)
    total_games += 1
    if session.is_won:
        wins += 1
    
    print(f'  Result: {\"Win\" if session.is_won else \"Loss\"} in {len(session.attempts)} attempts ({end-start:.2f}s)')

print(f'\n📊 Benchmark Results:')
print(f'Total games: {total_games}')
print(f'Wins: {wins}')
print(f'Win rate: {wins/total_games*100:.1f}%')
print(f'Average time: {total_time/total_games:.2f}s')
print(f'Total time: {total_time:.2f}s')
print('✅ Benchmark completed!')
"
    fi
    
    print_success "Benchmark completed!"
}

# Function to clean up
clean_up() {
    print_status "Cleaning up..."
    
    # Remove Python cache
    find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
    find . -name "*.pyc" -delete 2>/dev/null || true
    find . -name "*.pyo" -delete 2>/dev/null || true
    
    # Remove Docker containers and images (if Docker is available)
    if command -v docker &> /dev/null; then
        print_status "Cleaning Docker resources..."
        docker-compose down --remove-orphans 2>/dev/null || true
        docker system prune -f 2>/dev/null || true
    fi
    
    # Remove log files
    rm -rf logs/ 2>/dev/null || true
    rm -f *.log 2>/dev/null || true
    
    print_success "Cleanup completed!"
}

# Function to show usage
show_usage() {
    echo "Wordle AI Bot Deployment Script"
    echo ""
    echo "Usage: $0 [option]"
    echo ""
    echo "Options:"
    echo "  local      - Deploy locally with Python"
    echo "  docker     - Deploy using Docker"
    echo "  test       - Run test suite"
    echo "  demo       - Run demonstration"
    echo "  benchmark  - Run performance benchmark"
    echo "  clean      - Clean up temporary files"
    echo "  help       - Show this help message"
    echo ""
    echo "Examples:"
    echo "  $0 local     # Deploy locally"
    echo "  $0 docker    # Deploy with Docker"
    echo "  $0 test      # Run tests"
    echo "  $0 demo      # Run demo"
}

# Main script logic
case "${1:-help}" in
    "local")
        deploy_local
        ;;
    "docker")
        deploy_docker
        ;;
    "test")
        run_tests
        ;;
    "demo")
        run_demo
        ;;
    "benchmark")
        run_benchmark
        ;;
    "clean")
        clean_up
        ;;
    "help"|*)
        show_usage
        ;;
esac
