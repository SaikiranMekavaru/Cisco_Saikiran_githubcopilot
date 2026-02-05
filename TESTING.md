# Testing Configuration Guide

## Overview

This project uses **pytest** for testing with custom configurations to organize and run tests efficiently.

---

## Configuration Files

### 1. `pytest.ini` - Pytest Configuration
Main configuration file for pytest behavior:
- Test discovery patterns
- Output formatting
- Markers for test categorization
- Logging settings

### 2. `.coveragerc` - Coverage Configuration
Configuration for code coverage reports:
- Source paths to analyze
- Files to omit (venv, tests, etc.)
- Report formatting
- HTML and XML output settings

---

## Test Organization

### Test Markers

Tests are organized using pytest markers:

| Marker | Description | Usage |
|--------|-------------|-------|
| `@pytest.mark.crud` | CRUD operation tests | `pytest -m crud` |
| `@pytest.mark.analytics` | Analytics endpoint tests | `pytest -m analytics` |
| `@pytest.mark.consistency` | Cross-implementation tests | `pytest -m consistency` |
| `@pytest.mark.unit` | Unit tests | `pytest -m unit` |
| `@pytest.mark.integration` | Integration tests | `pytest -m integration` |
| `@pytest.mark.slow` | Slow-running tests | Skip with `-m "not slow"` |

---

## Running Tests

### Basic Commands

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest test_api.py

# Run specific test class
pytest test_api.py::TestSalesAnalyticsAPI

# Run specific test method
pytest test_api.py::TestSalesAnalyticsAPI::test_create_transaction
```

### Run by Category

```bash
# Run only CRUD tests
pytest -v -m crud

# Run only analytics tests
pytest -v -m analytics

# Run only consistency tests
pytest -v -m consistency

# Run CRUD and analytics tests
pytest -v -m "crud or analytics"

# Skip slow tests
pytest -v -m "not slow"
```

### Coverage Reports

```bash
# Run with coverage (uses .coveragerc)
pytest --cov=. --cov-report=html

# Run with terminal coverage report
pytest --cov=. --cov-report=term-missing

# Run specific tests with coverage
pytest test_api.py -v -m analytics --cov=. --cov-report=html

# Open HTML coverage report
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
```

### Parallel Execution (Optional)

```bash
# Install pytest-xdist first
pip install pytest-xdist

# Run tests in parallel
pytest -n auto

# Run with 4 workers
pytest -n 4
```

---

## Test Structure

### Test File: `test_api.py`

```python
class TestSalesAnalyticsAPI:
    
    # Fixtures
    @pytest.fixture
    def client_optimized(self):
        """Test client for optimized app"""
        ...
    
    # CRUD Tests (marked with @pytest.mark.crud)
    @pytest.mark.crud
    def test_create_transaction(self, client_optimized):
        ...
    
    # Analytics Tests (marked with @pytest.mark.analytics)
    @pytest.mark.analytics
    def test_total_sales_per_product(self, client_optimized):
        ...
    
    # Consistency Tests (marked with @pytest.mark.consistency)
    @pytest.mark.consistency
    @pytest.mark.analytics
    def test_both_apis_same_results(self, ...):
        ...
```

---

## Configuration Details

### pytest.ini Settings

```ini
[tool:pytest]
# Test discovery
python_files = test_*.py *_test.py
python_classes = Test*
python_functions = test_*

# Output options
addopts = -v --tb=short --strict-markers --disable-warnings

# Test paths
testpaths = .

# Markers (defined in this file)
markers =
    crud: CRUD operation tests
    analytics: Analytics endpoint tests
    consistency: Cross-implementation consistency tests
```

### .coveragerc Settings

```ini
[run]
source = .
omit = */venv/*, */tests/*, *test_*.py

[report]
precision = 2
show_missing = True

[html]
directory = htmlcov
```

---

## Coverage Goals

| Component | Target Coverage | Current Status |
|-----------|----------------|----------------|
| app_inefficient.py | 80%+ | ✅ |
| app_optimized.py | 80%+ | ✅ |
| models.py | 90%+ | ✅ |
| Overall | 85%+ | ✅ |

---

## Continuous Integration (CI)

### GitHub Actions Example

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.8'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run tests
        run: |
          pytest -v --cov=. --cov-report=xml
      - name: Upload coverage
        uses: codecov/codecov-action@v2
```

---

## Test Data

### Fixtures Provided

- `client_optimized` - Test client for optimized API
- `client_inefficient` - Test client for inefficient API
- `sample_transactions` - Sample transaction data

### Custom Test Data

```python
# Generate custom test data
from generate_data import generate_transactions

transactions = generate_transactions(1000)
```

---

## Troubleshooting

### Common Issues

**1. Tests can't find modules**
```bash
# Make sure you're in the project root
cd /Users/smekavar/Desktop/Cisco_Saikiran_githubcopilot

# Or add to PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

**2. Coverage report missing files**
```bash
# Check .coveragerc omit patterns
# Make sure source files are in the correct location
```

**3. Markers not recognized**
```bash
# Make sure pytest.ini is in project root
# Check that markers are defined in pytest.ini
```

**4. Import errors**
```bash
# Install all dependencies
pip install -r requirements.txt

# Check Python version (requires 3.8+)
python --version
```

---

## Best Practices

### Writing Tests

1. **Use descriptive names**
   ```python
   def test_create_transaction_with_valid_data(self):
       ...
   ```

2. **One assertion per test (when possible)**
   ```python
   def test_transaction_has_correct_customer_id(self):
       assert transaction.customer_id == 101
   ```

3. **Use fixtures for common setup**
   ```python
   @pytest.fixture
   def populated_store(self):
       store = TransactionStore()
       # Add test data
       return store
   ```

4. **Add markers for categorization**
   ```python
   @pytest.mark.crud
   @pytest.mark.unit
   def test_delete_transaction(self):
       ...
   ```

### Running Tests

1. **Run frequently** - Test after every change
2. **Run specific tests** - Use markers during development
3. **Check coverage** - Aim for 80%+ coverage
4. **Run full suite** - Before committing code

---

## Test Statistics

```bash
# Get test statistics
pytest --collect-only

# Show duration of tests
pytest --durations=10

# Show slowest tests
pytest --durations=0
```

---

## Quick Reference

```bash
# Common commands
pytest                          # Run all tests
pytest -v                       # Verbose output
pytest -v -m crud               # Run CRUD tests only
pytest --cov=. --cov-report=html # Coverage report
pytest -k "customer"            # Run tests matching "customer"
pytest --lf                     # Run last failed tests
pytest --ff                     # Run failed first, then others
pytest -x                       # Stop on first failure
pytest --maxfail=2              # Stop after 2 failures
```

---

## Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest-cov Documentation](https://pytest-cov.readthedocs.io/)
- [Coverage.py Documentation](https://coverage.readthedocs.io/)

---

**Ready to test? Run: `pytest -v`** ✅
