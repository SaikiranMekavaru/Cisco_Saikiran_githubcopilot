# Sales Analytics Flask API - Complexity Optimization Assignment

## Overview
This project demonstrates optimization of a Flask REST API for sales transaction data analysis, focusing on Time & Space Complexity improvements.

## Project Structure
```
.
├── app_inefficient.py      # Intentionally inefficient implementation
├── app_optimized.py        # Optimized implementation
├── models.py               # Data models
├── benchmark.py            # Performance benchmarking script
├── test_api.py            # Unit tests
├── requirements.txt        # Python dependencies
├── analysis.md            # Complexity analysis documentation
└── README.md              # This file
```

## API Endpoints

### 1. Transaction Management (CRUD)
- `POST /transactions` - Create a new transaction
- `GET /transactions` - Get all transactions (with optional filters)
- `GET /transactions/<id>` - Get a specific transaction
- `PUT /transactions/<id>` - Update a transaction
- `DELETE /transactions/<id>` - Delete a transaction

### 2. Analytics
- `GET /analytics/total-sales-per-product` - Calculate total sales grouped by product
- `GET /analytics/top-customers?limit=N` - Get top N customers by total spending
- `GET /analytics/filtered-sales?min_amount=X&max_amount=Y` - Get filtered transactions

## Setup Instructions

1. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the inefficient version:**
   ```bash
   python app_inefficient.py
   ```

4. **Run the optimized version:**
   ```bash
   python app_optimized.py
   ```

5. **Run benchmarks:**
   ```bash
   python benchmark.py
   ```

6. **Run tests:**
   ```bash
   pytest test_api.py -v
   
   # Run specific test categories
   pytest -v -m crud          # CRUD tests only
   pytest -v -m analytics     # Analytics tests only
   
   # Run with coverage
   pytest --cov=. --cov-report=html
   ```

## Key Optimizations

### Time Complexity Improvements
- **Product Sales Calculation**: O(n²) → O(n)
- **Top Customers**: O(n² log n) → O(n log n)
- **Filtered Results**: O(n²) → O(n)

### Space Complexity Improvements
- **Memory Usage**: Reduced unnecessary data duplication
- **In-place Operations**: Minimized intermediate data structures
- **Efficient Data Structures**: Using dictionaries for O(1) lookups

## Complexity Analysis

See [analysis.md](./analysis.md) for detailed complexity analysis of each endpoint.

## Performance Metrics

Benchmark results will show:
- Execution time comparison
- Memory usage comparison
- Scalability analysis with different data sizes

## Assignment Tasks

- [x] Analyze current inefficiencies
- [x] Identify time complexity bottlenecks
- [x] Identify space complexity issues
- [x] Refactor with optimizations
- [x] Create benchmarking suite
- [x] Validate correctness with tests
- [x] Document complexity analysis
