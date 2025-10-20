#!/usr/bin/env python3
"""Quick test to verify everything works"""

import json
import sys

def test_imports():
    """Test all imports work"""
    print("Testing imports...")
    try:
        from database import TransactionDB
        from analytics import SpendingAnalytics
        print("✅ Imports successful")
        return True
    except Exception as e:
        print(f"❌ Import failed: {e}")
        return False

def test_mock_data():
    """Test mock data loads"""
    print("\nTesting mock data...")
    try:
        with open('mock_emails.json', 'r') as f:
            emails = json.load(f)
        print(f"✅ Loaded {len(emails)} mock emails")
        return True
    except Exception as e:
        print(f"❌ Mock data failed: {e}")
        return False

def test_database():
    """Test database creation"""
    print("\nTesting database...")
    try:
        from database import TransactionDB
        db = TransactionDB("test.db")
        db.clear_all()
        count = db.load_mock_emails()
        print(f"✅ Database working, loaded {count} emails")
        
        # Cleanup
        import os
        if os.path.exists("test.db"):
            os.remove("test.db")
        return True
    except Exception as e:
        print(f"❌ Database failed: {e}")
        return False

def test_extraction():
    """Test extraction logic"""
    print("\nTesting extraction...")
    try:
        from demo_lightweight import LightweightExtractor
        extractor = LightweightExtractor()
        
        test_email = {
            'subject': 'Your Amazon order',
            'body': 'Order total: $99.99'
        }
        
        transaction, time_taken = extractor.extract_transaction(
            test_email['subject'],
            test_email['body']
        )
        
        if transaction and transaction['amount'] > 0:
            print(f"✅ Extraction working: ${transaction['amount']:.2f} from {transaction['merchant']}")
            return True
        else:
            print("❌ Extraction failed to detect purchase")
            return False
    except Exception as e:
        print(f"❌ Extraction failed: {e}")
        return False

def main():
    print("="*60)
    print("🧪 QUICK TEST SUITE")
    print("="*60 + "\n")
    
    tests = [
        test_imports,
        test_mock_data,
        test_database,
        test_extraction
    ]
    
    results = []
    for test in tests:
        results.append(test())
    
    print("\n" + "="*60)
    if all(results):
        print("✅ ALL TESTS PASSED - Ready for demo!")
        print("="*60)
        print("\nRun: python demo_lightweight.py")
        return 0
    else:
        print("❌ SOME TESTS FAILED - Check errors above")
        print("="*60)
        return 1

if __name__ == "__main__":
    sys.exit(main())


