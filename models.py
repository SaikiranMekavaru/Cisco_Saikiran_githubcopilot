"""
Data Models for Sales Analytics API
"""

from datetime import datetime
from typing import Dict, List, Optional


class Transaction:
    """Sales transaction model"""
    
    def __init__(self, transaction_id: int, customer_id: int, product_id: int, 
                 product_name: str, amount: float, quantity: int, 
                 timestamp: Optional[str] = None):
        self.transaction_id = transaction_id
        self.customer_id = customer_id
        self.product_id = product_id
        self.product_name = product_name
        self.amount = amount
        self.quantity = quantity
        self.timestamp = timestamp or datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        """Convert transaction to dictionary"""
        return {
            'transaction_id': self.transaction_id,
            'customer_id': self.customer_id,
            'product_id': self.product_id,
            'product_name': self.product_name,
            'amount': self.amount,
            'quantity': self.quantity,
            'timestamp': self.timestamp
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Transaction':
        """Create transaction from dictionary"""
        return cls(
            transaction_id=data['transaction_id'],
            customer_id=data['customer_id'],
            product_id=data['product_id'],
            product_name=data['product_name'],
            amount=data['amount'],
            quantity=data['quantity'],
            timestamp=data.get('timestamp')
        )


class TransactionStore:
    """In-memory storage for transactions"""
    
    def __init__(self):
        self.transactions: List[Transaction] = []
        self.next_id = 1
    
    def add(self, transaction: Transaction) -> Transaction:
        """Add a new transaction"""
        if transaction.transaction_id is None or transaction.transaction_id == 0:
            transaction.transaction_id = self.next_id
            self.next_id += 1
        self.transactions.append(transaction)
        return transaction
    
    def get_all(self) -> List[Transaction]:
        """Get all transactions"""
        return self.transactions
    
    def get_by_id(self, transaction_id: int) -> Optional[Transaction]:
        """Get transaction by ID"""
        for transaction in self.transactions:
            if transaction.transaction_id == transaction_id:
                return transaction
        return None
    
    def update(self, transaction_id: int, data: Dict) -> Optional[Transaction]:
        """Update a transaction"""
        transaction = self.get_by_id(transaction_id)
        if transaction:
            for key, value in data.items():
                if hasattr(transaction, key) and key != 'transaction_id':
                    setattr(transaction, key, value)
            return transaction
        return None
    
    def delete(self, transaction_id: int) -> bool:
        """Delete a transaction"""
        transaction = self.get_by_id(transaction_id)
        if transaction:
            self.transactions.remove(transaction)
            return True
        return False
    
    def clear(self):
        """Clear all transactions"""
        self.transactions.clear()
        self.next_id = 1
