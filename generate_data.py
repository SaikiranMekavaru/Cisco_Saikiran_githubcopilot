"""
Generate Sample Data for Testing
Creates realistic transaction data with configurable size
"""

import json
import random
from datetime import datetime, timedelta
from typing import List, Dict

# Sample data pools
PRODUCTS = [
    {"id": 1, "name": "Laptop Pro 15", "base_price": 1500},
    {"id": 2, "name": "Wireless Mouse", "base_price": 25},
    {"id": 3, "name": "Mechanical Keyboard", "base_price": 120},
    {"id": 4, "name": "27-inch Monitor", "base_price": 350},
    {"id": 5, "name": "USB-C Hub", "base_price": 60},
    {"id": 6, "name": "Webcam HD", "base_price": 80},
    {"id": 7, "name": "Desk Lamp LED", "base_price": 45},
    {"id": 8, "name": "Office Chair", "base_price": 200},
    {"id": 9, "name": "Standing Desk", "base_price": 400},
    {"id": 10, "name": "Noise Cancelling Headphones", "base_price": 250},
    {"id": 11, "name": "External SSD 1TB", "base_price": 150},
    {"id": 12, "name": "Laptop Stand", "base_price": 35},
    {"id": 13, "name": "Cable Management Kit", "base_price": 20},
    {"id": 14, "name": "Wireless Charger", "base_price": 30},
    {"id": 15, "name": "Phone Mount", "base_price": 15},
]

CUSTOMER_SEGMENTS = {
    "high_value": {"min_id": 1, "max_id": 20, "purchase_frequency": "high"},
    "medium_value": {"min_id": 21, "max_id": 100, "purchase_frequency": "medium"},
    "low_value": {"min_id": 101, "max_id": 500, "purchase_frequency": "low"},
}


def generate_transactions(num_transactions: int, 
                          days_back: int = 90,
                          seed: int = 42) -> List[Dict]:
    """
    Generate realistic transaction data
    
    Args:
        num_transactions: Number of transactions to generate
        days_back: Generate transactions over this many days
        seed: Random seed for reproducibility
    
    Returns:
        List of transaction dictionaries
    """
    random.seed(seed)
    transactions = []
    
    start_date = datetime.now() - timedelta(days=days_back)
    
    for i in range(1, num_transactions + 1):
        # Select customer (biased toward high-value customers)
        customer_segment = random.choices(
            ["high_value", "medium_value", "low_value"],
            weights=[0.3, 0.5, 0.2]  # 30% high-value, 50% medium, 20% low
        )[0]
        
        segment = CUSTOMER_SEGMENTS[customer_segment]
        customer_id = random.randint(segment["min_id"], segment["max_id"])
        
        # Select product
        product = random.choice(PRODUCTS)
        
        # Quantity (high-value customers buy more)
        if customer_segment == "high_value":
            quantity = random.randint(1, 5)
        elif customer_segment == "medium_value":
            quantity = random.randint(1, 3)
        else:
            quantity = 1
        
        # Add some price variation (±20%)
        price_variation = random.uniform(0.8, 1.2)
        amount = round(product["base_price"] * quantity * price_variation, 2)
        
        # Generate timestamp (more recent transactions more likely)
        days_offset = random.expovariate(1.0 / (days_back / 3))
        days_offset = min(days_offset, days_back)
        timestamp = start_date + timedelta(days=days_offset)
        
        transaction = {
            "transaction_id": i,
            "customer_id": customer_id,
            "product_id": product["id"],
            "product_name": product["name"],
            "amount": amount,
            "quantity": quantity,
            "timestamp": timestamp.isoformat()
        }
        
        transactions.append(transaction)
    
    # Sort by timestamp
    transactions.sort(key=lambda x: x["timestamp"])
    
    # Renumber transaction IDs
    for i, t in enumerate(transactions, 1):
        t["transaction_id"] = i
    
    return transactions


def generate_test_scenarios() -> Dict[str, List[Dict]]:
    """Generate different test scenarios"""
    scenarios = {
        "tiny": generate_transactions(10, days_back=7, seed=1),
        "small": generate_transactions(100, days_back=30, seed=2),
        "medium": generate_transactions(1000, days_back=90, seed=3),
        "large": generate_transactions(10000, days_back=180, seed=4),
        "xlarge": generate_transactions(50000, days_back=365, seed=5),
    }
    return scenarios


def save_to_file(transactions: List[Dict], filename: str):
    """Save transactions to JSON file"""
    with open(filename, 'w') as f:
        json.dump(transactions, f, indent=2)
    print(f"✅ Saved {len(transactions)} transactions to {filename}")


def print_statistics(transactions: List[Dict]):
    """Print statistics about the generated data"""
    print("\n" + "=" * 70)
    print("DATASET STATISTICS")
    print("=" * 70)
    
    total_transactions = len(transactions)
    unique_customers = len(set(t["customer_id"] for t in transactions))
    unique_products = len(set(t["product_name"] for t in transactions))
    total_revenue = sum(t["amount"] for t in transactions)
    avg_transaction = total_revenue / total_transactions if total_transactions > 0 else 0
    
    print(f"Total Transactions:  {total_transactions:,}")
    print(f"Unique Customers:    {unique_customers:,}")
    print(f"Unique Products:     {unique_products:,}")
    print(f"Total Revenue:       ${total_revenue:,.2f}")
    print(f"Avg Transaction:     ${avg_transaction:.2f}")
    
    # Top products
    from collections import Counter
    product_counts = Counter(t["product_name"] for t in transactions)
    print("\nTop 5 Products by Transaction Count:")
    for product, count in product_counts.most_common(5):
        print(f"  {product:30s} {count:5d} transactions")
    
    # Customer distribution
    customer_counts = Counter(t["customer_id"] for t in transactions)
    print(f"\nCustomer Distribution:")
    print(f"  Single purchase:     {sum(1 for c in customer_counts.values() if c == 1):,}")
    print(f"  2-5 purchases:       {sum(1 for c in customer_counts.values() if 2 <= c <= 5):,}")
    print(f"  6-10 purchases:      {sum(1 for c in customer_counts.values() if 6 <= c <= 10):,}")
    print(f"  11+ purchases:       {sum(1 for c in customer_counts.values() if c > 10):,}")
    
    print("=" * 70 + "\n")


def main():
    """Main function to generate sample data"""
    print("=" * 70)
    print("SALES DATA GENERATOR")
    print("=" * 70)
    
    # Generate all scenarios
    scenarios = generate_test_scenarios()
    
    # Save each scenario
    for name, transactions in scenarios.items():
        filename = f"sample_data_{name}.json"
        save_to_file(transactions, filename)
        print_statistics(transactions)
    
    print("✅ All sample data files generated!")
    print("\nGenerated files:")
    for name in scenarios.keys():
        print(f"  - sample_data_{name}.json")
    
    print("\nYou can now use these files to:")
    print("  1. Populate the APIs with realistic data")
    print("  2. Run comprehensive benchmarks")
    print("  3. Test edge cases and scenarios")
    
    # Generate a custom size if specified
    print("\n" + "=" * 70)
    custom_size = input("Generate custom size? Enter number (or press Enter to skip): ").strip()
    
    if custom_size.isdigit():
        size = int(custom_size)
        print(f"\nGenerating {size:,} transactions...")
        custom_transactions = generate_transactions(size)
        filename = f"sample_data_custom_{size}.json"
        save_to_file(custom_transactions, filename)
        print_statistics(custom_transactions)


if __name__ == "__main__":
    main()
