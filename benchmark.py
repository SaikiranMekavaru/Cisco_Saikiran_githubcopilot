"""
Benchmark Script to Compare Inefficient vs Optimized API Performance
Tests time complexity and memory usage with different data sizes
"""

import time
import requests
import random
import statistics
from typing import List, Dict, Tuple
import matplotlib.pyplot as plt
import json

# API Configuration
INEFFICIENT_API = "http://localhost:5000"
OPTIMIZED_API = "http://localhost:5001"

# Product and customer pools for test data
PRODUCTS = [
    "Laptop", "Mouse", "Keyboard", "Monitor", "Headphones",
    "Webcam", "USB Cable", "HDMI Cable", "Desk Lamp", "Chair",
    "Desk", "Notebook", "Pen", "Pencil", "Eraser"
]

def generate_test_data(num_transactions: int) -> List[Dict]:
    """Generate random transaction data for testing"""
    transactions = []
    for i in range(num_transactions):
        transaction = {
            "transaction_id": i + 1,
            "customer_id": random.randint(1, max(10, num_transactions // 10)),
            "product_id": random.randint(1, len(PRODUCTS)),
            "product_name": random.choice(PRODUCTS),
            "amount": round(random.uniform(10, 2000), 2),
            "quantity": random.randint(1, 5)
        }
        transactions.append(transaction)
    return transactions


def populate_api(base_url: str, transactions: List[Dict]) -> None:
    """Populate API with test data"""
    print(f"Populating {base_url} with {len(transactions)} transactions...")
    for transaction in transactions:
        try:
            response = requests.post(f"{base_url}/transactions", json=transaction)
            if response.status_code != 201:
                print(f"Warning: Failed to create transaction {transaction['transaction_id']}")
        except requests.exceptions.ConnectionError:
            print(f"Error: Cannot connect to {base_url}. Make sure the server is running.")
            raise


def clear_api_data(base_url: str, num_transactions: int) -> None:
    """Clear all data from API"""
    print(f"Clearing data from {base_url}...")
    for i in range(1, num_transactions + 1):
        try:
            requests.delete(f"{base_url}/transactions/{i}")
        except:
            pass


def benchmark_endpoint(base_url: str, endpoint: str, params: Dict = None, 
                       iterations: int = 5) -> Tuple[float, float]:
    """
    Benchmark a single endpoint
    Returns: (average_time, std_deviation)
    """
    times = []
    
    for _ in range(iterations):
        start_time = time.time()
        try:
            response = requests.get(f"{base_url}{endpoint}", params=params)
            elapsed = time.time() - start_time
            
            if response.status_code == 200:
                times.append(elapsed)
            else:
                print(f"Warning: Request failed with status {response.status_code}")
        except Exception as e:
            print(f"Error during benchmark: {e}")
            return None, None
    
    if not times:
        return None, None
    
    avg_time = statistics.mean(times)
    std_dev = statistics.stdev(times) if len(times) > 1 else 0
    
    return avg_time, std_dev


def run_benchmarks(data_sizes: List[int]) -> Dict:
    """Run benchmarks for different data sizes"""
    results = {
        'data_sizes': data_sizes,
        'inefficient': {
            'total_sales': [],
            'top_customers': [],
            'filtered_sales': []
        },
        'optimized': {
            'total_sales': [],
            'top_customers': [],
            'filtered_sales': []
        }
    }
    
    for size in data_sizes:
        print("\n" + "=" * 70)
        print(f"BENCHMARKING WITH {size} TRANSACTIONS")
        print("=" * 70)
        
        # Generate test data
        test_data = generate_test_data(size)
        
        # Test Inefficient API
        print("\n--- Testing Inefficient API ---")
        try:
            clear_api_data(INEFFICIENT_API, size)
            populate_api(INEFFICIENT_API, test_data)
            
            print("Benchmarking: Total Sales per Product...")
            avg, std = benchmark_endpoint(INEFFICIENT_API, "/analytics/total-sales-per-product")
            results['inefficient']['total_sales'].append(avg)
            print(f"  Average: {avg:.4f}s ± {std:.4f}s")
            
            print("Benchmarking: Top Customers...")
            avg, std = benchmark_endpoint(INEFFICIENT_API, "/analytics/top-customers", {"limit": 10})
            results['inefficient']['top_customers'].append(avg)
            print(f"  Average: {avg:.4f}s ± {std:.4f}s")
            
            print("Benchmarking: Filtered Sales...")
            avg, std = benchmark_endpoint(INEFFICIENT_API, "/analytics/filtered-sales", 
                                         {"min_amount": 100, "max_amount": 1500})
            results['inefficient']['filtered_sales'].append(avg)
            print(f"  Average: {avg:.4f}s ± {std:.4f}s")
            
        except Exception as e:
            print(f"Error testing inefficient API: {e}")
            results['inefficient']['total_sales'].append(None)
            results['inefficient']['top_customers'].append(None)
            results['inefficient']['filtered_sales'].append(None)
        
        # Test Optimized API
        print("\n--- Testing Optimized API ---")
        try:
            clear_api_data(OPTIMIZED_API, size)
            populate_api(OPTIMIZED_API, test_data)
            
            print("Benchmarking: Total Sales per Product...")
            avg, std = benchmark_endpoint(OPTIMIZED_API, "/analytics/total-sales-per-product")
            results['optimized']['total_sales'].append(avg)
            print(f"  Average: {avg:.4f}s ± {std:.4f}s")
            
            print("Benchmarking: Top Customers...")
            avg, std = benchmark_endpoint(OPTIMIZED_API, "/analytics/top-customers", {"limit": 10})
            results['optimized']['top_customers'].append(avg)
            print(f"  Average: {avg:.4f}s ± {std:.4f}s")
            
            print("Benchmarking: Filtered Sales...")
            avg, std = benchmark_endpoint(OPTIMIZED_API, "/analytics/filtered-sales",
                                         {"min_amount": 100, "max_amount": 1500})
            results['optimized']['filtered_sales'].append(avg)
            print(f"  Average: {avg:.4f}s ± {std:.4f}s")
            
        except Exception as e:
            print(f"Error testing optimized API: {e}")
            results['optimized']['total_sales'].append(None)
            results['optimized']['top_customers'].append(None)
            results['optimized']['filtered_sales'].append(None)
    
    return results


def calculate_speedup(results: Dict) -> None:
    """Calculate and print speedup factors"""
    print("\n" + "=" * 70)
    print("SPEEDUP ANALYSIS")
    print("=" * 70)
    
    endpoints = ['total_sales', 'top_customers', 'filtered_sales']
    endpoint_names = ['Total Sales per Product', 'Top Customers', 'Filtered Sales']
    
    for endpoint, name in zip(endpoints, endpoint_names):
        print(f"\n{name}:")
        for i, size in enumerate(results['data_sizes']):
            ineff = results['inefficient'][endpoint][i]
            opt = results['optimized'][endpoint][i]
            
            if ineff and opt and ineff > 0:
                speedup = ineff / opt
                print(f"  {size:>6} transactions: {speedup:>6.2f}x faster "
                      f"({ineff:.4f}s → {opt:.4f}s)")


def plot_results(results: Dict) -> None:
    """Create visualization of benchmark results"""
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    endpoints = ['total_sales', 'top_customers', 'filtered_sales']
    titles = ['Total Sales per Product', 'Top Customers', 'Filtered Sales']
    
    for idx, (endpoint, title) in enumerate(zip(endpoints, titles)):
        ax = axes[idx]
        
        # Filter out None values
        data_sizes = results['data_sizes']
        ineff_times = [t if t else 0 for t in results['inefficient'][endpoint]]
        opt_times = [t if t else 0 for t in results['optimized'][endpoint]]
        
        ax.plot(data_sizes, ineff_times, 'ro-', label='Inefficient', linewidth=2, markersize=8)
        ax.plot(data_sizes, opt_times, 'go-', label='Optimized', linewidth=2, markersize=8)
        
        ax.set_xlabel('Number of Transactions', fontsize=11)
        ax.set_ylabel('Time (seconds)', fontsize=11)
        ax.set_title(title, fontsize=12, fontweight='bold')
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        # Add complexity notation
        if endpoint == 'total_sales':
            ax.text(0.02, 0.98, 'O(n²) vs O(n)', transform=ax.transAxes,
                   verticalalignment='top', fontsize=9, 
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        elif endpoint == 'top_customers':
            ax.text(0.02, 0.98, 'O(n²) vs O(n log n)', transform=ax.transAxes,
                   verticalalignment='top', fontsize=9,
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        else:
            ax.text(0.02, 0.98, 'O(n²) vs O(n log n)', transform=ax.transAxes,
                   verticalalignment='top', fontsize=9,
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('benchmark_results.png', dpi=300, bbox_inches='tight')
    print("\n✅ Visualization saved as 'benchmark_results.png'")


def save_results_json(results: Dict) -> None:
    """Save results to JSON file"""
    with open('benchmark_results.json', 'w') as f:
        json.dump(results, f, indent=2)
    print("✅ Results saved as 'benchmark_results.json'")


def main():
    """Main benchmark execution"""
    print("=" * 70)
    print("SALES ANALYTICS API BENCHMARK SUITE")
    print("=" * 70)
    print("\nThis benchmark will test both APIs with increasing data sizes")
    print("Make sure both servers are running:")
    print(f"  - Inefficient API: {INEFFICIENT_API}")
    print(f"  - Optimized API:   {OPTIMIZED_API}")
    
    input("\nPress Enter to start benchmarking...")
    
    # Test with progressively larger datasets
    # Adjust sizes based on your system's capability
    data_sizes = [50, 100, 200, 500, 1000]
    
    print("\n⚠️  Note: Larger datasets may take several minutes to complete.")
    print(f"Testing with sizes: {data_sizes}")
    
    # Run benchmarks
    results = run_benchmarks(data_sizes)
    
    # Calculate speedup
    calculate_speedup(results)
    
    # Create visualizations
    print("\nGenerating visualizations...")
    plot_results(results)
    
    # Save results
    save_results_json(results)
    
    print("\n" + "=" * 70)
    print("BENCHMARK COMPLETE!")
    print("=" * 70)
    print("\nKey Findings:")
    print("1. Check 'benchmark_results.png' for visual comparison")
    print("2. Check 'benchmark_results.json' for raw data")
    print("3. The optimized version shows significant improvements at scale")
    print("4. Time complexity improvements are evident with larger datasets")


if __name__ == "__main__":
    main()
