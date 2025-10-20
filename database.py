import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional

class TransactionDB:
    def __init__(self, db_path: str = "transactions.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Initialize SQLite database with schema"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Emails table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS emails (
                id INTEGER PRIMARY KEY,
                subject TEXT NOT NULL,
                body TEXT NOT NULL,
                sender TEXT,
                timestamp TEXT NOT NULL,
                processed BOOLEAN DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Transactions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email_id INTEGER NOT NULL,
                merchant TEXT NOT NULL,
                amount REAL NOT NULL,
                currency TEXT DEFAULT 'USD',
                category TEXT,
                transaction_date TEXT,
                extracted_at TEXT DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (email_id) REFERENCES emails (id)
            )
        ''')
        
        # Analytics cache table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analytics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                metric_name TEXT NOT NULL,
                metric_value TEXT NOT NULL,
                calculated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def load_mock_emails(self, json_path: str = "mock_emails.json"):
        """Load mock emails from JSON file"""
        with open(json_path, 'r') as f:
            emails = json.load(f)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for email in emails:
            cursor.execute('''
                INSERT OR REPLACE INTO emails (id, subject, body, sender, timestamp, processed)
                VALUES (?, ?, ?, ?, ?, 0)
            ''', (email['id'], email['subject'], email['body'], 
                  email.get('sender', ''), email['timestamp']))
        
        conn.commit()
        conn.close()
        return len(emails)
    
    def get_unprocessed_emails(self) -> List[Dict]:
        """Get all unprocessed emails"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM emails WHERE processed = 0 ORDER BY timestamp
        ''')
        
        emails = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return emails
    
    def save_transaction(self, email_id: int, transaction: Dict):
        """Save extracted transaction"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO transactions 
            (email_id, merchant, amount, currency, category, transaction_date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            email_id,
            transaction.get('merchant', 'Unknown'),
            transaction.get('amount', 0.0),
            transaction.get('currency', 'USD'),
            transaction.get('category', 'Other'),
            transaction.get('date', '')
        ))
        
        # Mark email as processed
        cursor.execute('UPDATE emails SET processed = 1 WHERE id = ?', (email_id,))
        
        conn.commit()
        conn.close()
    
    def mark_email_processed(self, email_id: int):
        """Mark email as processed (no transaction found)"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('UPDATE emails SET processed = 1 WHERE id = ?', (email_id,))
        conn.commit()
        conn.close()
    
    def get_all_transactions(self) -> List[Dict]:
        """Get all transactions"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM transactions ORDER BY transaction_date DESC')
        transactions = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return transactions
    
    def clear_all(self):
        """Clear all data (for fresh demo runs)"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('DELETE FROM transactions')
        cursor.execute('DELETE FROM emails')
        cursor.execute('DELETE FROM analytics')
        conn.commit()
        conn.close()


