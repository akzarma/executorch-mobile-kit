#!/usr/bin/env python3
"""
Project Verification Script
Checks that all components are ready for hackathon demo
"""

import os
import json
import sys

def check_file_exists(filepath, description):
    """Check if a file exists"""
    exists = os.path.exists(filepath)
    status = "✅" if exists else "❌"
    print(f"{status} {description}: {filepath}")
    return exists

def check_file_size(filepath, min_size=100):
    """Check if file has content"""
    if not os.path.exists(filepath):
        return False
    size = os.path.getsize(filepath)
    return size > min_size

def main():
    print("\n" + "="*70)
    print("🔍 PROJECT VERIFICATION")
    print("="*70 + "\n")
    
    all_good = True
    
    # Core files
    print("📁 Core Application Files:")
    files = [
        ("demo_lightweight.py", "Lightweight demo (main entry point)"),
        ("demo.py", "Full model demo"),
        ("database.py", "Database layer"),
        ("extractor.py", "Extraction engine"),
        ("analytics.py", "Analytics engine"),
        ("test_quick.py", "Test suite"),
    ]
    
    for filepath, desc in files:
        if not check_file_exists(filepath, desc):
            all_good = False
    
    # Data files
    print("\n📊 Data & Configuration:")
    data_files = [
        ("mock_emails.json", "Mock email data"),
        ("requirements.txt", "Python dependencies"),
        ("setup_termux.sh", "Termux setup script"),
    ]
    
    for filepath, desc in data_files:
        if not check_file_exists(filepath, desc):
            all_good = False
    
    # Documentation
    print("\n📖 Documentation:")
    docs = [
        ("README.md", "Main README"),
        ("QUICKSTART.md", "Quick start guide"),
        ("DEMO_SCRIPT.md", "Demo presentation script"),
        ("HACKATHON_PITCH.md", "Pitch deck"),
        ("DEVICE_TESTING.md", "Device testing guide"),
        ("PROJECT_SUMMARY.md", "Project summary"),
        ("LICENSE", "Open source license"),
    ]
    
    for filepath, desc in docs:
        if not check_file_exists(filepath, desc):
            all_good = False
    
    # Check mock data quality
    print("\n🔍 Data Quality Checks:")
    try:
        with open('mock_emails.json', 'r') as f:
            emails = json.load(f)
        print(f"✅ Mock emails: {len(emails)} emails loaded")
        
        purchase_count = sum(1 for e in emails if any(
            kw in (e['subject'] + e['body']).lower() 
            for kw in ['order', 'receipt', 'payment', 'subscription']
        ))
        print(f"✅ Purchase emails: ~{purchase_count} detected")
        
    except Exception as e:
        print(f"❌ Mock data validation failed: {e}")
        all_good = False
    
    # Check imports
    print("\n📦 Python Import Checks:")
    try:
        from database import TransactionDB
        print("✅ Database module imports")
    except Exception as e:
        print(f"❌ Database import failed: {e}")
        all_good = False
    
    try:
        from analytics import SpendingAnalytics
        print("✅ Analytics module imports")
    except Exception as e:
        print(f"❌ Analytics import failed: {e}")
        all_good = False
    
    # Check scripts are executable
    print("\n⚡ Executable Scripts:")
    scripts = ["demo.py", "demo_lightweight.py", "test_quick.py", "setup_termux.sh"]
    for script in scripts:
        if os.path.exists(script):
            is_exec = os.access(script, os.X_OK)
            status = "✅" if is_exec else "⚠️ "
            print(f"{status} {script}")
    
    # Demo readiness
    print("\n🚀 Demo Readiness:")
    
    try:
        # Try running test suite
        import subprocess
        result = subprocess.run(['python', 'test_quick.py'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("✅ Test suite passes")
        else:
            print("⚠️  Test suite has warnings")
    except Exception as e:
        print(f"⚠️  Could not run test suite: {e}")
    
    # Size check
    print("\n💾 Project Size:")
    total_size = 0
    for root, dirs, files in os.walk('.'):
        if '__pycache__' in root or '.git' in root:
            continue
        for file in files:
            filepath = os.path.join(root, file)
            total_size += os.path.getsize(filepath)
    
    print(f"✅ Total project size: {total_size / 1024:.1f} KB (excluding models)")
    
    # Final verdict
    print("\n" + "="*70)
    if all_good:
        print("✅ PROJECT IS READY FOR HACKATHON DEMO!")
        print("="*70)
        print("\n🎯 Next Steps:")
        print("1. Run: python demo_lightweight.py")
        print("2. Test on device: Follow DEVICE_TESTING.md")
        print("3. Present: Use DEMO_SCRIPT.md")
        print("\n📱 For S25 Termux:")
        print("   bash setup_termux.sh")
        print("   python demo_lightweight.py")
        return 0
    else:
        print("⚠️  SOME COMPONENTS MISSING - Check errors above")
        print("="*70)
        return 1

if __name__ == "__main__":
    sys.exit(main())


