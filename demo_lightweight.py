#!/usr/bin/env python3
"""
Lightweight Demo - Works WITHOUT downloading TinyLlama
Uses rule-based extraction for quick testing
"""

import time
from database import TransactionDB
from analytics import SpendingAnalytics

class LightweightExtractor:
    """Rule-based extractor for quick demo without model download"""
    
    def extract_transaction(self, email_subject: str, email_body: str):
        """Extract transaction using rules (fast, no ML)"""
        start = time.time()
        
        # Check if it's a purchase email
        purchase_keywords = ['order', 'receipt', 'payment', 'subscription', 'invoice', 
                           'charged', 'total', 'purchase', 'bill']
        
        text = (email_subject + " " + email_body).lower()
        if not any(keyword in text for keyword in purchase_keywords):
            return None, time.time() - start
        
        # Extract merchant
        import re
        merchant = "Unknown"
        merchants = {
            'amazon': 'Amazon',
            'uber': 'Uber',
            'starbucks': 'Starbucks',
            'netflix': 'Netflix',
            'spotify': 'Spotify',
            'github': 'GitHub',
            'chipotle': 'Chipotle',
            'adobe': 'Adobe',
            'doordash': 'DoorDash',
            'apple': 'Apple',
            'icloud': 'Apple iCloud',
            'disney': 'Disney+',
            'target': 'Target',
            'costco': 'Costco',
            'reddit': 'Reddit',
            'whole foods': 'Whole Foods'
        }
        
        for key, name in merchants.items():
            if key in text:
                merchant = name
                break
        
        # Extract amount
        amount = 0.0
        amount_patterns = [
            r'total:?\s*\$?(\d+\.\d{2})',
            r'amount:?\s*\$?(\d+\.\d{2})',
            r'\$(\d+\.\d{2})',
        ]
        
        for pattern in amount_patterns:
            match = re.search(pattern, email_body, re.IGNORECASE)
            if match:
                amount = float(match.group(1))
                break
        
        # Categorize
        categories = {
            'Food & Dining': ['starbucks', 'chipotle', 'doordash', 'restaurant'],
            'Transportation': ['uber', 'lyft'],
            'Subscriptions': ['netflix', 'spotify', 'github', 'adobe', 'disney', 'apple', 'reddit'],
            'Retail': ['amazon', 'target'],
            'Groceries': ['whole foods', 'costco'],
        }
        
        category = 'Other'
        for cat, keywords in categories.items():
            if any(kw in text for kw in keywords):
                category = cat
                break
        
        # Extract date
        date_match = re.search(r'202\d-\d{2}-\d{2}', email_body)
        date = date_match.group() if date_match else ""
        
        transaction = {
            'merchant': merchant,
            'amount': amount,
            'currency': 'USD',
            'category': category,
            'date': date
        }
        
        return transaction, time.time() - start

def main():
    print("\n" + "="*70)
    print("🔒 ON-DEVICE EMAIL FINANCIAL EXTRACTOR (Lightweight Demo)")
    print("="*70)
    print("Privacy-first transaction extraction")
    print("✅ All processing happens locally - zero cloud calls")
    print("✅ Rule-based extraction (for quick testing)")
    print("="*70 + "\n")
    
    db = TransactionDB()
    extractor = LightweightExtractor()
    analytics = SpendingAnalytics()
    
    # Clear and load data
    print("🧹 Resetting database...")
    db.clear_all()
    
    print("📧 Loading mock emails...")
    count = db.load_mock_emails()
    print(f"✅ Loaded {count} emails\n")
    
    print("🚀 Processing emails...\n")
    
    emails = db.get_unprocessed_emails()
    total_time = 0
    purchase_count = 0
    
    for i, email in enumerate(emails, 1):
        print(f"[{i}/{len(emails)}] {email['subject'][:50]}...")
        
        transaction, inference_time = extractor.extract_transaction(
            email['subject'],
            email['body']
        )
        
        total_time += inference_time
        
        if transaction and transaction['amount'] > 0:
            db.save_transaction(email['id'], transaction)
            purchase_count += 1
            print(f"      ✅ ${transaction['amount']:.2f} - {transaction['merchant']} ({transaction['category']})")
        else:
            db.mark_email_processed(email['id'])
            print(f"      ⏭️  Not a purchase")
        
        print(f"         Processing: {inference_time*1000:.1f}ms\n")
    
    print("="*70)
    print(f"✅ Processed {len(emails)} emails in {total_time:.2f}s")
    print(f"   Found {purchase_count} purchases")
    print("="*70 + "\n")
    
    # Show analytics
    analytics.print_report()

if __name__ == "__main__":
    main()


