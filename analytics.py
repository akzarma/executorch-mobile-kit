"""
Analytics Generator
Computes spending insights from local SQLite database
"""

from typing import Dict, List
from collections import defaultdict
from datetime import datetime
import sqlite3

class SpendingAnalytics:
    def __init__(self, db_path: str = "transactions.db"):
        self.db_path = db_path
    
    def get_total_spending(self) -> float:
        """Calculate total spending across all transactions"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT SUM(amount) FROM transactions')
        result = cursor.fetchone()[0]
        conn.close()
        return result or 0.0
    
    def get_spending_by_category(self) -> Dict[str, float]:
        """Calculate spending by category"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT category, SUM(amount) as total
            FROM transactions
            GROUP BY category
            ORDER BY total DESC
        ''')
        results = cursor.fetchall()
        conn.close()
        return {row[0]: row[1] for row in results}
    
    def get_top_merchants(self, limit: int = 5) -> List[Dict]:
        """Get top merchants by spending"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT merchant, SUM(amount) as total, COUNT(*) as count
            FROM transactions
            GROUP BY merchant
            ORDER BY total DESC
            LIMIT ?
        ''', (limit,))
        results = cursor.fetchall()
        conn.close()
        return [
            {'merchant': row[0], 'total': row[1], 'count': row[2]}
            for row in results
        ]
    
    def get_average_transaction(self) -> float:
        """Calculate average transaction amount"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT AVG(amount) FROM transactions')
        result = cursor.fetchone()[0]
        conn.close()
        return result or 0.0
    
    def get_transaction_count(self) -> int:
        """Get total transaction count"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM transactions')
        result = cursor.fetchone()[0]
        conn.close()
        return result
    
    def get_category_breakdown(self) -> Dict[str, Dict]:
        """Get detailed breakdown by category"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            SELECT category, 
                   SUM(amount) as total,
                   AVG(amount) as average,
                   COUNT(*) as count
            FROM transactions
            GROUP BY category
            ORDER BY total DESC
        ''')
        results = cursor.fetchall()
        conn.close()
        
        return {
            row[0]: {
                'total': row[1],
                'average': row[2],
                'count': row[3],
                'percentage': 0  # Will calculate after
            }
            for row in results
        }
    
    def generate_full_report(self) -> Dict:
        """Generate comprehensive analytics report"""
        total = self.get_total_spending()
        category_breakdown = self.get_category_breakdown()
        
        # Calculate percentages
        for category, data in category_breakdown.items():
            if total > 0:
                data['percentage'] = (data['total'] / total) * 100
        
        return {
            'summary': {
                'total_spending': total,
                'transaction_count': self.get_transaction_count(),
                'average_transaction': self.get_average_transaction()
            },
            'by_category': category_breakdown,
            'top_merchants': self.get_top_merchants(5)
        }
    
    def print_report(self):
        """Print formatted analytics report to console"""
        report = self.generate_full_report()
        
        print("\n" + "="*60)
        print("📊 SPENDING ANALYTICS DASHBOARD")
        print("="*60)
        
        # Summary
        summary = report['summary']
        print(f"\n💰 SUMMARY")
        print(f"   Total Spending: ${summary['total_spending']:.2f}")
        print(f"   Transactions: {summary['transaction_count']}")
        print(f"   Average: ${summary['average_transaction']:.2f}")
        
        # Category breakdown
        print(f"\n📂 SPENDING BY CATEGORY")
        for category, data in report['by_category'].items():
            bar_length = int(data['percentage'] / 2)  # Scale to 50 chars max
            bar = "█" * bar_length
            print(f"   {category:20s} ${data['total']:8.2f} ({data['percentage']:5.1f}%) {bar}")
            print(f"   {'':20s} Avg: ${data['average']:.2f} | Count: {data['count']}")
        
        # Top merchants
        print(f"\n🏪 TOP MERCHANTS")
        for i, merchant in enumerate(report['top_merchants'], 1):
            print(f"   {i}. {merchant['merchant']:20s} ${merchant['total']:8.2f} ({merchant['count']} transactions)")
        
        print("\n" + "="*60)
        print("✅ All data processed and stored locally on device")
        print("="*60 + "\n")
        
        return report


