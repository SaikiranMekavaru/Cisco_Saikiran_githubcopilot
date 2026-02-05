# Getting Started Guide

## Quick Start Tutorial

### Step 1: Setup Environment

```bash
cd /Users/smekavar/Desktop/Cisco_Saikiran_githubcopilot

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Understanding the Project

This project contains **two implementations** of the same Flask API:

1. **`app_inefficient.py`** - Intentionally uses poor algorithms
   - O(n²) time complexity in analytics
   - Excessive memory usage
   - Bubble sort O(n²)
   - Nested loops for grouping

2. **`app_optimized.py`** - Uses efficient algorithms
   - O(n) or O(n log n) time complexity
   - Minimal memory overhead
   - Hash maps for O(1) lookups
   - Built-in timsort O(n log n)

### Step 3: Run the Inefficient API

Open a terminal and run:

```bash
python app_inefficient.py
```

The server will start at `http://localhost:5000`

### Step 4: Test the Inefficient API

Open another terminal and test the endpoints:

```bash
# Create a transaction
curl -X POST http://localhost:5000/transactions \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 101,
    "product_id": 1,
    "product_name": "Laptop",
    "amount": 1200.00,
    "quantity": 1
  }'

# Get all transactions
curl http://localhost:5000/transactions

# Get total sales per product
curl http://localhost:5000/analytics/total-sales-per-product

# Get top customers
curl http://localhost:5000/analytics/top-customers?limit=5

# Get filtered sales
curl "http://localhost:5000/analytics/filtered-sales?min_amount=100&max_amount=1500"
```

### Step 5: Run the Optimized API

Open another terminal and run:

```bash
python app_optimized.py
```

The server will start at `http://localhost:5001`

### Step 6: Test the Optimized API

```bash
# Test the same endpoints on port 5001
curl http://localhost:5001/analytics/total-sales-per-product
curl http://localhost:5001/analytics/top-customers?limit=5
curl "http://localhost:5001/analytics/filtered-sales?min_amount=100&max_amount=1500"
```

### Step 7: Run Unit Tests

```bash
# Run all tests (uses pytest.ini configuration)
pytest test_api.py -v

# Run specific test
pytest test_api.py::TestSalesAnalyticsAPI::test_total_sales_per_product -v

# Run with coverage (uses .coveragerc configuration)
pytest test_api.py --cov=. --cov-report=html

# Run only CRUD tests
pytest test_api.py -v -m crud

# Run only analytics tests
pytest test_api.py -v -m analytics
```

### Step 8: Run Benchmarks

With both servers running (ports 5000 and 5001):

```bash
python benchmark.py
```

This will:
- Test both APIs with increasing data sizes (50, 100, 200, 500, 1000)
- Measure execution time for each endpoint
- Calculate speedup factors
- Generate visualization (`benchmark_results.png`)
- Save raw data (`benchmark_results.json`)

---

## Understanding the Code

### Key Inefficiency Patterns (app_inefficient.py)

#### 1. Nested Loops for Grouping - O(n²)

```python
# BAD: O(n²)
unique_products = []
for t in transactions:              # O(n)
    found = False
    for p in unique_products:        # O(n)
        if p == t.product_name:
            found = True
            break
    if not found:
        unique_products.append(t.product_name)

# Then iterate again for each product
for product in unique_products:     # O(k)
    for t in transactions:          # O(n)
        if t.product_name == product:
            total += t.amount
```

#### 2. Bubble Sort - O(n²)

```python
# BAD: O(n²)
for i in range(n):
    for j in range(0, n - i - 1):
        if result[j]['amount'] < result[j + 1]['amount']:
            result[j], result[j + 1] = result[j + 1], result[j]
```

#### 3. Multiple Data Passes - O(n*m)

```python
# BAD: Separate pass for each filter
if min_amount:
    filtered = []
    for t in all_transactions:  # O(n)
        if t['amount'] >= min_amount:
            filtered.append(t)

if max_amount:
    filtered = []
    for t in all_transactions:  # O(n) again!
        if t['amount'] <= max_amount:
            filtered.append(t)
```

---

### Key Optimization Patterns (app_optimized.py)

#### 1. Hash Map Grouping - O(n)

```python
# GOOD: O(n)
from collections import defaultdict

product_stats = defaultdict(lambda: {
    'total_amount': 0,
    'total_quantity': 0,
    'transaction_count': 0
})

# Single pass!
for t in transactions:
    product_stats[t.product_name]['total_amount'] += t.amount
    product_stats[t.product_name]['total_quantity'] += t.quantity
    product_stats[t.product_name]['transaction_count'] += 1
```

#### 2. Built-in Timsort - O(n log n)

```python
# GOOD: O(n log n)
result.sort(key=lambda x: x['total_amount'], reverse=True)
```

#### 3. Single-Pass Filtering - O(n)

```python
# GOOD: Single pass with all conditions
result = [
    t.to_dict()
    for t in transactions
    if (min_amount is None or t.amount >= min_amount) and
       (max_amount is None or t.amount <= max_amount)
]
```

---

## API Endpoints Reference

### CRUD Operations

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/transactions` | Create new transaction |
| GET | `/transactions` | Get all transactions (supports filters) |
| GET | `/transactions/<id>` | Get specific transaction |
| PUT | `/transactions/<id>` | Update transaction |
| DELETE | `/transactions/<id>` | Delete transaction |

### Analytics

| Endpoint | Description | Parameters |
|----------|-------------|------------|
| `/analytics/total-sales-per-product` | Total sales by product | None |
| `/analytics/top-customers` | Top customers by spending | `limit` (default: 10) |
| `/analytics/filtered-sales` | Filter by amount range | `min_amount`, `max_amount` |

---

## Expected Benchmark Results

### Small Dataset (100 transactions)
- **Total Sales**: 10-20x faster
- **Top Customers**: 5-10x faster
- **Filtered Sales**: 5-15x faster

### Medium Dataset (1,000 transactions)
- **Total Sales**: 100-500x faster
- **Top Customers**: 50-200x faster
- **Filtered Sales**: 50-200x faster

### Large Dataset (10,000 transactions)
- **Total Sales**: 1000-10000x faster
- **Top Customers**: 500-5000x faster
- **Filtered Sales**: 500-5000x faster

---

## Assignment Tasks Checklist

- [ ] **Analyze** - Review both implementations, identify inefficiencies
- [ ] **Document** - Read `analysis.md` for complexity breakdown
- [ ] **Run Tests** - Execute `pytest test_api.py -v`
- [ ] **Compare** - Run both APIs and observe behavior
- [ ] **Benchmark** - Execute `python benchmark.py`
- [ ] **Visualize** - Review generated graphs
- [ ] **Understand** - Explain why optimizations work
- [ ] **Extend** - Add your own optimizations or features

---

## Learning Objectives

By completing this assignment, you will understand:

1. **Time Complexity**
   - How O(n²) vs O(n) affects real performance
   - When to use hash maps vs linear search
   - Built-in vs custom algorithms

2. **Space Complexity**
   - Memory overhead of data duplication
   - Efficient data structures
   - In-place operations

3. **Real-World Impact**
   - Scalability considerations
   - Performance bottlenecks
   - Trade-offs in optimization

4. **Best Practices**
   - Use appropriate data structures
   - Minimize data passes
   - Leverage built-in functions
   - Profile before optimizing

---

## Advanced Exercises

1. **Add Caching**: Implement Redis caching for analytics results
2. **Database Integration**: Replace in-memory store with SQLite/PostgreSQL
3. **Pagination**: Add pagination to endpoints
4. **Rate Limiting**: Implement rate limiting
5. **Additional Analytics**: Add more complex queries
6. **Async Processing**: Use async/await for I/O operations
7. **Indexing**: Implement proper database indexes

---

## Troubleshooting

### Port Already in Use

```bash
# Kill process on port 5000
lsof -ti:5000 | xargs kill -9

# Or use different ports in code
app.run(debug=True, port=5002)
```

### Module Not Found

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Benchmark Connection Error

Make sure both APIs are running:
- Inefficient: `http://localhost:5000`
- Optimized: `http://localhost:5001`

---

## Resources

- **Time Complexity**: [Big O Notation Guide](https://www.bigocheatsheet.com/)
- **Python Performance**: [Python Wiki](https://wiki.python.org/moin/TimeComplexity)
- **Flask Documentation**: [Flask Official Docs](https://flask.palletsprojects.com/)
- **Data Structures**: [Python Collections](https://docs.python.org/3/library/collections.html)

---

## Questions to Consider

1. Why does the optimized version scale better?
2. What is the trade-off between time and space complexity?
3. When would the inefficient version be acceptable?
4. How would you optimize for a database backend?
5. What other bottlenecks might exist in production?

---

## Next Steps

After completing this assignment:

1. Review the complexity analysis in `analysis.md`
2. Experiment with different data sizes
3. Try implementing your own optimizations
4. Consider database indexing strategies
5. Explore distributed caching solutions
