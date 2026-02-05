"""
INEFFICIENT Flask API Implementation
This version intentionally uses poor time and space complexity patterns
"""

from flask import Flask, request, jsonify
from models import Transaction, TransactionStore
from typing import List, Dict

app = Flask(__name__)
store = TransactionStore()

# ============================================================================
# CRUD Operations
# ============================================================================

@app.route('/transactions', methods=['POST'])
def create_transaction():
    """
    Create a new transaction
    Time Complexity: O(1) - acceptable
    Space Complexity: O(1) - acceptable
    """
    data = request.get_json()
    
    # Validation (inefficient: creates multiple copies)
    validated_data = {}
    for key in data.keys():  # Unnecessary iteration
        validated_data[key] = data[key]
    
    transaction = Transaction(
        transaction_id=0,
        customer_id=validated_data['customer_id'],
        product_id=validated_data['product_id'],
        product_name=validated_data['product_name'],
        amount=validated_data['amount'],
        quantity=validated_data['quantity']
    )
    
    store.add(transaction)
    return jsonify(transaction.to_dict()), 201


@app.route('/transactions', methods=['GET'])
def get_all_transactions():
    """
    Get all transactions with optional filters
    
    INEFFICIENCY #1: Multiple passes through data
    Time Complexity: O(n * m) where n=transactions, m=filter_keys
    Space Complexity: O(n) - creates multiple intermediate lists
    """
    transactions = store.get_all()
    
    # Inefficient: Convert to dict first (unnecessary)
    all_data = []
    for t in transactions:
        all_data.append(t.to_dict())
    
    # Inefficient filtering: Multiple passes
    customer_id = request.args.get('customer_id', type=int)
    if customer_id:
        filtered_data = []
        for item in all_data:  # O(n)
            if item['customer_id'] == customer_id:
                filtered_data.append(item)
        all_data = filtered_data
    
    product_id = request.args.get('product_id', type=int)
    if product_id:
        filtered_data = []
        for item in all_data:  # O(n) again
            if item['product_id'] == product_id:
                filtered_data.append(item)
        all_data = filtered_data
    
    # Inefficient: Create another copy for response
    response_data = []
    for item in all_data:
        response_data.append(item)
    
    return jsonify(response_data), 200


@app.route('/transactions/<int:transaction_id>', methods=['GET'])
def get_transaction(transaction_id):
    """
    Get a specific transaction
    Time Complexity: O(n) - linear search (could be O(1) with dict)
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
# Analytics Endpoints - INTENTIONALLY INEFFICIENT
# ============================================================================

@app.route('/analytics/total-sales-per-product', methods=['GET'])
def get_total_sales_per_product():
    """
    Calculate total sales per product
    
    INEFFICIENCY #2: Nested loops for grouping
    Time Complexity: O(n²) - nested iteration
    Space Complexity: O(n) - stores intermediate results inefficiently
    
    PROBLEM: For each unique product, we iterate through ALL transactions
    """
    transactions = store.get_all()
    
    # Inefficient: Find unique products with nested loop
    unique_products = []
    for t in transactions:  # O(n)
        found = False
        for p in unique_products:  # O(n) worst case
            if p == t.product_name:
                found = True
                break
        if not found:
            unique_products.append(t.product_name)
    
    # Inefficient: Calculate totals with nested loops
    result = []
    for product in unique_products:  # O(k) where k = unique products
        total_amount = 0
        total_quantity = 0
        count = 0
        
        # Nested loop: O(n)
        for t in transactions:
            if t.product_name == product:
                total_amount += t.amount
                total_quantity += t.quantity
                count += 1
        
        # Create multiple dict copies (waste space)
        temp_dict = {}
        temp_dict['product_name'] = product
        temp_dict['total_amount'] = total_amount
        temp_dict['total_quantity'] = total_quantity
        temp_dict['transaction_count'] = count
        
        final_dict = {}
        for key in temp_dict:
            final_dict[key] = temp_dict[key]
        
        result.append(final_dict)
    
    # Inefficient sorting: Creates multiple copies
    sorted_result = []
    for item in result:
        sorted_result.append(item)
    
    # Bubble sort (O(n²)) instead of using built-in sort
    n = len(sorted_result)
    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_result[j]['total_amount'] < sorted_result[j + 1]['total_amount']:
                sorted_result[j], sorted_result[j + 1] = sorted_result[j + 1], sorted_result[j]
    
    return jsonify(sorted_result), 200


@app.route('/analytics/top-customers', methods=['GET'])
def get_top_customers():
    """
    Get top N customers by total spending
    
    INEFFICIENCY #3: Quadratic complexity for aggregation
    Time Complexity: O(n² + k log k) where n=transactions, k=unique customers
    Space Complexity: O(n) - multiple unnecessary copies
    """
    transactions = store.get_all()
    limit = request.args.get('limit', default=10, type=int)
    
    # Inefficient: Find unique customers with nested loop - O(n²)
    unique_customers = []
    for t in transactions:
        found = False
        for c in unique_customers:
            if c == t.customer_id:
                found = True
                break
        if not found:
            unique_customers.append(t.customer_id)
    
    # Inefficient: Calculate spending with nested loops - O(n²)
    customer_data = []
    for customer_id in unique_customers:
        total_spent = 0
        transaction_count = 0
        
        # Nested loop
        for t in transactions:
            if t.customer_id == customer_id:
                total_spent += t.amount
                transaction_count += 1
        
        # Create unnecessary copies
        temp = {
            'customer_id': customer_id,
            'total_spent': total_spent,
            'transaction_count': transaction_count
        }
        copy_temp = {}
        for k, v in temp.items():
            copy_temp[k] = v
        customer_data.append(copy_temp)
    
    # Inefficient sorting with bubble sort - O(n²)
    n = len(customer_data)
    for i in range(n):
        for j in range(0, n - i - 1):
            if customer_data[j]['total_spent'] < customer_data[j + 1]['total_spent']:
                customer_data[j], customer_data[j + 1] = customer_data[j + 1], customer_data[j]
    
    # Create yet another copy for result
    result = []
    for i in range(min(limit, len(customer_data))):
        item_copy = {}
        for k, v in customer_data[i].items():
            item_copy[k] = v
        result.append(item_copy)
    
    return jsonify(result), 200


@app.route('/analytics/filtered-sales', methods=['GET'])
def get_filtered_sales():
    """
    Get transactions filtered by amount range
    
    INEFFICIENCY #4: Multiple passes and unnecessary operations
    Time Complexity: O(n * m) - multiple filtering passes
    Space Complexity: O(n) - multiple intermediate lists
    """
    transactions = store.get_all()
    min_amount = request.args.get('min_amount', type=float)
    max_amount = request.args.get('max_amount', type=float)
    
    # Inefficient: Convert all to dict first
    all_transactions = []
    for t in transactions:
        all_transactions.append(t.to_dict())
    
    # Inefficient: Filter in separate passes
    if min_amount is not None:
        filtered = []
        for t in all_transactions:  # O(n)
            if t['amount'] >= min_amount:
                temp_copy = {}
                for k, v in t.items():
                    temp_copy[k] = v
                filtered.append(temp_copy)
        all_transactions = filtered
    
    if max_amount is not None:
        filtered = []
        for t in all_transactions:  # O(n) again
            if t['amount'] <= max_amount:
                temp_copy = {}
                for k, v in t.items():
                    temp_copy[k] = v
                filtered.append(temp_copy)
        all_transactions = filtered
    
    # Inefficient: Sort with bubble sort - O(n²)
    n = len(all_transactions)
    for i in range(n):
        for j in range(0, n - i - 1):
            if all_transactions[j]['amount'] < all_transactions[j + 1]['amount']:
                all_transactions[j], all_transactions[j + 1] = all_transactions[j + 1], all_transactions[j]
    
    # Create final copy
    result = []
    for item in all_transactions:
        final_copy = {}
        for k, v in item.items():
            final_copy[k] = v
        result.append(final_copy)
    
    return jsonify(result), 200


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'running',
        'version': 'inefficient',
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
    print("INEFFICIENT Flask API Running")
    print("=" * 60)
    print("This version uses intentionally poor algorithms:")
    print("- O(n²) complexity in analytics endpoints")
    print("- Multiple unnecessary data copies")
    print("- Bubble sort instead of efficient sorting")
    print("- Nested loops for grouping operations")
    print("=" * 60)
    
    app.run(debug=True, port=5000)
