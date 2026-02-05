"""
OPTIMIZED Flask API Implementation
This version uses efficient algorithms with optimal time and space complexity
"""

from flask import Flask, request, jsonify
from models import Transaction, TransactionStore
from typing import List, Dict
from collections import defaultdict

app = Flask(__name__)
store = TransactionStore()

# ============================================================================
# CRUD Operations
# ============================================================================

@app.route('/transactions', methods=['POST'])
def create_transaction():
    """
    Create a new transaction
    Time Complexity: O(1) - constant time
    Space Complexity: O(1) - constant space
    """
    data = request.get_json()
    
    # Direct access, no unnecessary copying
    transaction = Transaction(
        transaction_id=0,
        customer_id=data['customer_id'],
        product_id=data['product_id'],
        product_name=data['product_name'],
        amount=data['amount'],
        quantity=data['quantity']
    )
    
    store.add(transaction)
    return jsonify(transaction.to_dict()), 201


@app.route('/transactions', methods=['GET'])
def get_all_transactions():
    """
    Get all transactions with optional filters
    
    OPTIMIZATION: Single pass filtering
    Time Complexity: O(n) - single iteration
    Space Complexity: O(n) - only necessary result list
    """
    transactions = store.get_all()
    
    # Get filters once
    customer_id = request.args.get('customer_id', type=int)
    product_id = request.args.get('product_id', type=int)
    
    # Single-pass filtering with list comprehension
    result = [
        t.to_dict()
        for t in transactions
        if (customer_id is None or t.customer_id == customer_id) and
           (product_id is None or t.product_id == product_id)
    ]
    
    return jsonify(result), 200


@app.route('/transactions/<int:transaction_id>', methods=['GET'])
def get_transaction(transaction_id):
    """
    Get a specific transaction
    Time Complexity: O(n) - linear search (acceptable for current store)
    Note: Could be O(1) with dict-based storage
    """
    transaction = store.get_by_id(transaction_id)
    if transaction:
        return jsonify(transaction.to_dict()), 200
    return jsonify({'error': 'Transaction not found'}), 404


@app.route('/transactions/<int:transaction_id>', methods=['PUT'])
def update_transaction(transaction_id):
    """
    Update a transaction
    Time Complexity: O(n) - linear search
    """
    data = request.get_json()
    transaction = store.update(transaction_id, data)
    if transaction:
        return jsonify(transaction.to_dict()), 200
    return jsonify({'error': 'Transaction not found'}), 404


@app.route('/transactions/<int:transaction_id>', methods=['DELETE'])
def delete_transaction(transaction_id):
    """
    Delete a transaction
    Time Complexity: O(n) - linear search + removal
    """
    if store.delete(transaction_id):
        return jsonify({'message': 'Transaction deleted'}), 200
    return jsonify({'error': 'Transaction not found'}), 404


# ============================================================================
# Analytics Endpoints - OPTIMIZED
# ============================================================================

@app.route('/analytics/total-sales-per-product', methods=['GET'])
def get_total_sales_per_product():
    """
    Calculate total sales per product
    
    OPTIMIZATION: Single pass with dictionary (hash map)
    Time Complexity: O(n + k log k) where n=transactions, k=unique products
    - O(n) for aggregation (single pass)
    - O(k log k) for sorting
    
    Space Complexity: O(k) where k=unique products
    - Only stores aggregated results, not duplicates
    
    IMPROVEMENT: O(n²) → O(n)
    """
    transactions = store.get_all()
    
    # Single pass aggregation using defaultdict - O(n)
    product_stats = defaultdict(lambda: {
        'total_amount': 0,
        'total_quantity': 0,
        'transaction_count': 0
    })
    
    for t in transactions:
        product_stats[t.product_name]['total_amount'] += t.amount
        product_stats[t.product_name]['total_quantity'] += t.quantity
        product_stats[t.product_name]['transaction_count'] += 1
    
    # Convert to list format - O(k)
    result = [
        {
            'product_name': product,
            'total_amount': stats['total_amount'],
            'total_quantity': stats['total_quantity'],
            'transaction_count': stats['transaction_count']
        }
        for product, stats in product_stats.items()
    ]
    
    # Efficient sorting using built-in timsort - O(k log k)
    result.sort(key=lambda x: x['total_amount'], reverse=True)
    
    return jsonify(result), 200


@app.route('/analytics/top-customers', methods=['GET'])
def get_top_customers():
    """
    Get top N customers by total spending
    
    OPTIMIZATION: Single pass aggregation with efficient sorting
    Time Complexity: O(n + k log k) where n=transactions, k=unique customers
    - O(n) for aggregation
    - O(k log k) for sorting (timsort)
    
    Space Complexity: O(k) - only unique customers
    
    IMPROVEMENT: O(n²) → O(n log n)
    """
    transactions = store.get_all()
    limit = request.args.get('limit', default=10, type=int)
    
    # Single pass aggregation - O(n)
    customer_stats = defaultdict(lambda: {
        'total_spent': 0,
        'transaction_count': 0
    })
    
    for t in transactions:
        customer_stats[t.customer_id]['total_spent'] += t.amount
        customer_stats[t.customer_id]['transaction_count'] += 1
    
    # Convert to list - O(k)
    result = [
        {
            'customer_id': customer_id,
            'total_spent': stats['total_spent'],
            'transaction_count': stats['transaction_count']
        }
        for customer_id, stats in customer_stats.items()
    ]
    
    # Efficient sorting - O(k log k)
    result.sort(key=lambda x: x['total_spent'], reverse=True)
    
    # Return only top N - O(1) slicing
    return jsonify(result[:limit]), 200


@app.route('/analytics/filtered-sales', methods=['GET'])
def get_filtered_sales():
    """
    Get transactions filtered by amount range
    
    OPTIMIZATION: Single pass with combined filtering
    Time Complexity: O(n log n) where n=matching transactions
    - O(n) for filtering
    - O(n log n) for sorting
    
    Space Complexity: O(m) where m=filtered results
    
    IMPROVEMENT: O(n²) → O(n log n)
    """
    transactions = store.get_all()
    min_amount = request.args.get('min_amount', type=float)
    max_amount = request.args.get('max_amount', type=float)
    
    # Single-pass filtering with list comprehension - O(n)
    result = [
        t.to_dict()
        for t in transactions
        if (min_amount is None or t.amount >= min_amount) and
           (max_amount is None or t.amount <= max_amount)
    ]
    
    # Efficient sorting using timsort - O(n log n)
    result.sort(key=lambda x: x['amount'], reverse=True)
    
    return jsonify(result), 200


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'running',
        'version': 'optimized',
        'transaction_count': len(store.get_all())
    }), 200


if __name__ == '__main__':
    # Add some sample data for testing
    sample_transactions = [
        Transaction(1, 101, 1, "Laptop", 1200.00, 1),
        Transaction(2, 102, 2, "Mouse", 25.00, 2),
        Transaction(3, 101, 3, "Keyboard", 75.00, 1),
        Transaction(4, 103, 1, "Laptop", 1200.00, 1),
        Transaction(5, 102, 2, "Mouse", 25.00, 1),
    ]
    
    for t in sample_transactions:
        store.add(t)
    
    print("=" * 60)
    print("OPTIMIZED Flask API Running")
    print("=" * 60)
    print("This version uses efficient algorithms:")
    print("- O(n) complexity with hash maps for aggregation")
    print("- O(n log n) sorting with timsort")
    print("- Single-pass filtering")
    print("- Minimal memory overhead")
    print("=" * 60)
    
    app.run(debug=True, port=5001)
