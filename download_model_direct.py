#!/usr/bin/env python3
"""
Download TinyLLaMA directly using huggingface_hub
Bypasses the lzma issue
"""

from huggingface_hub import snapshot_download
import os
import json

def download_tinyllama_direct():
    print("="*70)
    print("🚀 DOWNLOADING TINYLLAMA (Direct Method)")
    print("="*70)
    
    model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    output_dir = "android-app/app/src/main/assets/tinyllama"
    
    print(f"\n📦 Model: {model_id}")
    print(f"📁 Output: {output_dir}")
    print("\n⏳ Downloading model files (~2.2GB)...")
    print("This will take 5-10 minutes depending on your internet speed.\n")
    
    try:
        # Download all model files
        local_dir = snapshot_download(
            repo_id=model_id,
            local_dir=output_dir,
            local_dir_use_symlinks=False
        )
        
        print(f"\n✅ Model downloaded to: {local_dir}")
        
        # Create Android config
        config = {
            "model_name": "TinyLlama-1.1B-Chat-v1.0",
            "model_type": "llama",
            "categories": [
                "Food & Dining",
                "Transportation",
                "Subscriptions",
                "Retail",
                "Groceries",
                "Entertainment",
                "Other"
            ],
            "temperature": 0.1,
            "max_new_tokens": 100,
            "system_prompt": "You are a financial transaction classifier. Extract merchant, amount, and category from emails."
        }
        
        with open(f"{output_dir}/android_config.json", "w") as f:
            json.dump(config, f, indent=2)
        
        # Calculate size
        total_size = 0
        for root, dirs, files in os.walk(output_dir):
            for file in files:
                filepath = os.path.join(root, file)
                total_size += os.path.getsize(filepath)
        
        size_mb = total_size / (1024 * 1024)
        
        print("\n" + "="*70)
        print("✅ DOWNLOAD COMPLETE!")
        print("="*70)
        print(f"\n📊 Total size: {size_mb:.1f} MB")
        print(f"📁 Location: {output_dir}")
        
        # List files
        print("\n📦 Files downloaded:")
        for file in sorted(os.listdir(output_dir)):
            if not file.startswith('.'):
                filepath = os.path.join(output_dir, file)
                if os.path.isfile(filepath):
                    file_size = os.path.getsize(filepath) / (1024 * 1024)
                    print(f"  • {file} ({file_size:.1f} MB)")
        
        print("\n🚀 Model ready for Android integration!")
        print("   Next: Update Android app to load and use this model")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = download_tinyllama_direct()
    if not success:
        print("\n❌ Download failed. Check your internet connection and try again.")

