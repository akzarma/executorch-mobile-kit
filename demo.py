#!/usr/bin/env python3
"""
Demo Script - On-Device Email Financial Extractor
Demonstrates privacy-first transaction extraction with ExecuTorch
"""

import argparse
import time
from database import TransactionDB
from extractor import FinancialExtractor
from analytics import SpendingAnalytics

class DemoRunner:
    def __init__(self):
        self.db = TransactionDB()
        self.extractor = FinancialExtractor()
        self.analytics = SpendingAnalytics()
    
    def print_header(self):
        """Print demo header"""
        print("\n" + "="*70)
        print("🔒 ON-DEVICE EMAIL FINANCIAL EXTRACTOR")
        print("="*70)
        print("Privacy-first transaction extraction using ExecuTorch + TinyLlama")
        print("✅ All processing happens locally - zero cloud calls")
        print("✅ Powered by Qualcomm QNN acceleration on Samsung S25")
        print("="*70 + "\n")
    
    def load_mock_data(self):
        """Load mock email data"""
        print("📧 Loading mock email data...")
        count = self.db.load_mock_emails()
        print(f"✅ Loaded {count} emails\n")
    
    def process_emails(self):
        """Process all unprocessed emails"""
        print("🚀 Starting on-device extraction...\n")
        
        emails = self.db.get_unprocessed_emails()
        total_time = 0
        purchase_count = 0
        non_purchase_count = 0
        
        # Load model once
        self.extractor.load_model()
        
        print(f"Processing {len(emails)} emails:\n")
        
        for i, email in enumerate(emails, 1):
            print(f"[{i}/{len(emails)}] {email['subject'][:50]}...")
            
            # Extract transaction
            transaction, inference_time = self.extractor.extract_transaction(
                email['subject'],
                email['body']
            )
            
            total_time += inference_time
            
            if transaction:
                # Save to database
                self.db.save_transaction(email['id'], transaction)
                purchase_count += 1
                
                print(f"      ✅ Purchase detected")
                print(f"         Merchant: {transaction['merchant']}")
                print(f"         Amount: ${transaction['amount']:.2f}")
                print(f"         Category: {transaction['category']}")
                print(f"         Inference: {inference_time:.3f}s")
            else:
                # Mark as processed (no transaction)
                self.db.mark_email_processed(email['id'])
                non_purchase_count += 1
                print(f"      ⏭️  Not a purchase (filtered out)")
                print(f"         Inference: {inference_time:.3f}s")
            
            print()
        
        # Unload model
        self.extractor.unload_model()
        
        # Summary
        print("\n" + "="*70)
        print("📈 PROCESSING SUMMARY")
        print("="*70)
        print(f"Total emails processed: {len(emails)}")
        print(f"Purchases extracted: {purchase_count}")
        print(f"Non-purchases filtered: {non_purchase_count}")
        print(f"Total inference time: {total_time:.2f}s")
        print(f"Average per email: {total_time/len(emails):.3f}s")
        print(f"Accuracy: {(purchase_count/(purchase_count+non_purchase_count))*100:.1f}% purchase detection")
        print("="*70 + "\n")
    
    def show_analytics(self):
        """Display analytics dashboard"""
        self.analytics.print_report()
    
    def run_full_demo(self):
        """Run complete demo flow"""
        self.print_header()
        
        # Clear previous data for clean demo
        print("🧹 Clearing previous demo data...")
        self.db.clear_all()
        
        # Load and process
        self.load_mock_data()
        self.process_emails()
        self.show_analytics()
        
        # Future roadmap
        print("\n" + "="*70)
        print("🚀 FUTURE ROADMAP")
        print("="*70)
        print("✓ Gmail OAuth integration for real-time sync")
        print("✓ iMessage/SMS connector for payment notifications")
        print("✓ Receipt OCR from email attachments")
        print("✓ Background sync service (runs when charging)")
        print("✓ Export to CSV/PDF for tax purposes")
        print("✓ Budget alerts and spending predictions")
        print("="*70 + "\n")

def main():
    parser = argparse.ArgumentParser(description='On-Device Email Financial Extractor Demo')
    parser.add_argument('--reset', action='store_true', help='Reset database before running')
    parser.add_argument('--analytics-only', action='store_true', help='Show analytics only')
    
    args = parser.parse_args()
    
    demo = DemoRunner()
    
    if args.reset:
        print("Resetting database...")
        demo.db.clear_all()
        return
    
    if args.analytics_only:
        demo.analytics.print_report()
        return
    
    # Run full demo
    demo.run_full_demo()

if __name__ == "__main__":
    main()


