"""
Unit Tests for Sales Analytics API
Tests both CRUD operations and analytics endpoints
"""

import pytest
import sys
import json
from typing import List, Dict

# Import from both implementations
sys.path.insert(0, '.')

# We'll test with the optimized version, but tests apply to both
from app_optimized import app as optimized_app
from app_inefficient import app as inefficient_app
from models import TransactionStore, Transaction


class TestSalesAnalyticsAPI:
    """Test suite for Sales Analytics API"""
    
    @pytest.fixture
    def client_optimized(self):
        """Create test client for optimized app"""
        optimized_app.config['TESTING'] = True
        with optimized_app.test_client() as client:
            yield client
    
    @pytest.fixture
    def client_inefficient(self):
        """Create test client for inefficient app"""
        inefficient_app.config['TESTING'] = True
        with inefficient_app.test_client() as client:
            yield client
    
    @pytest.fixture
    def sample_transactions(self) -> List[Dict]:
        """Sample transaction data for testing"""
        return [
            {
                "transaction_id": 1,
                "customer_id": 101,
                "product_id": 1,
                "product_name": "Laptop",
                "amount": 1200.00,
                "quantity": 1
            },
            {
                "transaction_id": 2,
                "customer_id": 102,
                "product_id": 2,
                "product_name": "Mouse",
                "amount": 25.00,
                "quantity": 2
            },
            {
                "transaction_id": 3,
                "customer_id": 101,
                "product_id": 3,
                "product_name": "Keyboard",
                "amount": 75.00,
                "quantity": 1
            },
            {
                "transaction_id": 4,
                "customer_id": 103,
                "product_id": 1,
                "product_name": "Laptop",
                "amount": 1200.00,
                "quantity": 1
            },
            {
                "transaction_id": 5,
                "customer_id": 102,
                "product_id": 2,
                "product_name": "Mouse",
                "amount": 25.00,
                "quantity": 1
            }
        ]
    
    # ========================================================================
    # CRUD Tests
    # ========================================================================
    
    @pytest.mark.crud
    def test_create_transaction(self, client_optimized):
        """Test creating a new transaction"""
        transaction = {
            "customer_id": 101,
            "product_id": 1,
            "product_name": "Laptop",
            "amount": 1200.00,
            "quantity": 1
        }
        
        response = client_optimized.post('/transactions',
                                        data=json.dumps(transaction),
                                        content_type='application/json')
        
        assert response.status_code == 201
        data = json.loads(response.data)
        assert data['customer_id'] == 101
        assert data['product_name'] == "Laptop"
        assert 'transaction_id' in data
    
    @pytest.mark.crud
    def test_get_all_transactions(self, client_optimized, sample_transactions):
        """Test retrieving all transactions"""
        # Create sample transactions
        for t in sample_transactions[:3]:
            client_optimized.post('/transactions',
                                 data=json.dumps(t),
                                 content_type='application/json')
        
        response = client_optimized.get('/transactions')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert len(data) >= 3
    
    @pytest.mark.crud
    def test_get_transaction_by_id(self, client_optimized, sample_transactions):
        """Test retrieving a specific transaction"""
        # Create a transaction
        t = sample_transactions[0]
        create_response = client_optimized.post('/transactions',
                                               data=json.dumps(t),
                                               content_type='application/json')
        created = json.loads(create_response.data)
        transaction_id = created['transaction_id']
        
        # Retrieve it
        response = client_optimized.get(f'/transactions/{transaction_id}')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['customer_id'] == t['customer_id']
    
    @pytest.mark.crud
    def test_update_transaction(self, client_optimized, sample_transactions):
        """Test updating a transaction"""
        # Create a transaction
        t = sample_transactions[0]
        create_response = client_optimized.post('/transactions',
                                               data=json.dumps(t),
                                               content_type='application/json')
        created = json.loads(create_response.data)
        transaction_id = created['transaction_id']
        
        # Update it
        update_data = {"amount": 1500.00}
        response = client_optimized.put(f'/transactions/{transaction_id}',
                                       data=json.dumps(update_data),
                                       content_type='application/json')
        
        assert response.status_code == 200
        data = json.loads(response.data)
        assert data['amount'] == 1500.00
    
    @pytest.mark.crud
    def test_delete_transaction(self, client_optimized, sample_transactions):
        """Test deleting a transaction"""
        # Create a transaction
        t = sample_transactions[0]
        create_response = client_optimized.post('/transactions',
                                               data=json.dumps(t),
                                               content_type='application/json')
        created = json.loads(create_response.data)
        transaction_id = created['transaction_id']
        
        # Delete it
        response = client_optimized.delete(f'/transactions/{transaction_id}')
        assert response.status_code == 200
        
        # Verify it's gone
        get_response = client_optimized.get(f'/transactions/{transaction_id}')
        assert get_response.status_code == 404
    
    @pytest.mark.crud
    def test_filter_by_customer(self, client_optimized, sample_transactions):
        """Test filtering transactions by customer_id"""
        # Create sample transactions
        for t in sample_transactions:
            client_optimized.post('/transactions',
                                 data=json.dumps(t),
                                 content_type='application/json')
        
        # Filter by customer 101
        response = client_optimized.get('/transactions?customer_id=101')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert all(t['customer_id'] == 101 for t in data)
    
    @pytest.mark.crud
    def test_filter_by_product(self, client_optimized, sample_transactions):
        """Test filtering transactions by product_id"""
        # Create sample transactions
        for t in sample_transactions:
            client_optimized.post('/transactions',
                                 data=json.dumps(t),
                                 content_type='application/json')
        
        # Filter by product 2
        response = client_optimized.get('/transactions?product_id=2')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert all(t['product_id'] == 2 for t in data)
    
    # ========================================================================
    # Analytics Tests
    # ========================================================================
    
    @pytest.mark.analytics
    def test_total_sales_per_product(self, client_optimized, sample_transactions):
        """Test calculating total sales per product"""
        # Create sample transactions
        for t in sample_transactions:
            client_optimized.post('/transactions',
                                 data=json.dumps(t),
                                 content_type='application/json')
        
        response = client_optimized.get('/analytics/total-sales-per-product')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        
        # Find Laptop in results
        laptop_sales = next((p for p in data if p['product_name'] == 'Laptop'), None)
        assert laptop_sales is not None
        assert laptop_sales['total_amount'] == 2400.00  # 2 laptops at 1200 each
        assert laptop_sales['transaction_count'] == 2
    
    @pytest.mark.analytics
    def test_top_customers(self, client_optimized, sample_transactions):
        """Test getting top customers by spending"""
        # Create sample transactions
        for t in sample_transactions:
            client_optimized.post('/transactions',
                                 data=json.dumps(t),
                                 content_type='application/json')
        
        response = client_optimized.get('/analytics/top-customers?limit=3')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert len(data) <= 3
        
        # Customer 101 should be top (1200 + 75 = 1275)
        assert data[0]['customer_id'] == 101
        assert data[0]['total_spent'] == 1275.00
    
    @pytest.mark.analytics
    def test_filtered_sales(self, client_optimized, sample_transactions):
        """Test filtering sales by amount range"""
        # Create sample transactions
        for t in sample_transactions:
            client_optimized.post('/transactions',
                                 data=json.dumps(t),
                                 content_type='application/json')
        
        # Filter for amounts between 50 and 1000
        response = client_optimized.get('/analytics/filtered-sales?min_amount=50&max_amount=1000')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        
        # Should only include Keyboard (75)
        assert all(50 <= t['amount'] <= 1000 for t in data)
    
    @pytest.mark.analytics
    def test_filtered_sales_min_only(self, client_optimized, sample_transactions):
        """Test filtering with only minimum amount"""
        # Create sample transactions
        for t in sample_transactions:
            client_optimized.post('/transactions',
                                 data=json.dumps(t),
                                 content_type='application/json')
        
        response = client_optimized.get('/analytics/filtered-sales?min_amount=100')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert all(t['amount'] >= 100 for t in data)
    
    @pytest.mark.unit
    def test_health_check(self, client_optimized):
        """Test health check endpoint"""
        response = client_optimized.get('/health')
        assert response.status_code == 200
        
        data = json.loads(response.data)
        assert data['status'] == 'running'
        assert 'transaction_count' in data
    
    # ========================================================================
    # Consistency Tests (Both Implementations Should Give Same Results)
    # ========================================================================
    
    @pytest.mark.consistency
    @pytest.mark.analytics
    def test_both_apis_same_results_total_sales(self, client_optimized, 
                                                 client_inefficient, 
                                                 sample_transactions):
        """Verify both implementations return same results for total sales"""
        # Populate both APIs
        for t in sample_transactions:
            client_optimized.post('/transactions',
                                 data=json.dumps(t),
                                 content_type='application/json')
            client_inefficient.post('/transactions',
                                   data=json.dumps(t),
                                   content_type='application/json')
        
        # Get results from both
        opt_response = client_optimized.get('/analytics/total-sales-per-product')
        ineff_response = client_inefficient.get('/analytics/total-sales-per-product')
        
        opt_data = json.loads(opt_response.data)
        ineff_data = json.loads(ineff_response.data)
        
        # Both should have same products with same totals
        assert len(opt_data) == len(ineff_data)
        
        for opt_item in opt_data:
            ineff_item = next((p for p in ineff_data 
                             if p['product_name'] == opt_item['product_name']), None)
            assert ineff_item is not None
            assert opt_item['total_amount'] == ineff_item['total_amount']
    
    @pytest.mark.consistency
    @pytest.mark.analytics
    def test_both_apis_same_results_top_customers(self, client_optimized,
                                                   client_inefficient,
                                                   sample_transactions):
        """Verify both implementations return same results for top customers"""
        # Populate both APIs
        for t in sample_transactions:
            client_optimized.post('/transactions',
                                 data=json.dumps(t),
                                 content_type='application/json')
            client_inefficient.post('/transactions',
                                   data=json.dumps(t),
                                   content_type='application/json')
        
        # Get results from both
        opt_response = client_optimized.get('/analytics/top-customers?limit=10')
        ineff_response = client_inefficient.get('/analytics/top-customers?limit=10')
        
        opt_data = json.loads(opt_response.data)
        ineff_data = json.loads(ineff_response.data)
        
        # Same number of customers
        assert len(opt_data) == len(ineff_data)
        
        # Same customer IDs in same order
        opt_ids = [c['customer_id'] for c in opt_data]
        ineff_ids = [c['customer_id'] for c in ineff_data]
        assert opt_ids == ineff_ids


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
