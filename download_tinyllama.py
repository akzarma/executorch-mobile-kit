#!/usr/bin/env python3
"""
Download TinyLLaMA for Android deployment
Uses the official TinyLlama-1.1B-Chat model
"""

import torch
import os
import json
from transformers import AutoTokenizer, AutoModelForCausalLM

def download_and_prepare_tinyllama():
    print("="*70)
    print("🚀 DOWNLOADING TINYLLAMA FOR ANDROID")
    print("="*70)
    
    model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    output_dir = "android-app/app/src/main/assets/tinyllama"
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"\n📦 Model: {model_name}")
    print(f"📁 Output: {output_dir}")
    print("\n⏳ Downloading ~2.2GB (this will take a few minutes)...\n")
    
    try:
        # Download tokenizer
        print("1️⃣ Downloading tokenizer...")
        tokenizer = AutoTokenizer.from_pretrained(model_name, trust_remote_code=True)
        tokenizer.save_pretrained(output_dir)
        print("✅ Tokenizer downloaded\n")
        
        # Download model
        print("2️⃣ Downloading model weights...")
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float32,
            low_cpu_mem_usage=True,
            trust_remote_code=True
        )
        print("✅ Model downloaded\n")
        
        # Save model
        print("3️⃣ Saving model to assets...")
        model.save_pretrained(output_dir, max_shard_size="2GB")
        print("✅ Model saved\n")
        
        # Create config for Android app
        config = {
            "model_name": "TinyLlama-1.1B-Chat-v1.0",
            "model_type": "llama",
            "hidden_size": 2048,
            "num_hidden_layers": 22,
            "num_attention_heads": 32,
            "vocab_size": 32000,
            "max_position_embeddings": 2048,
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
            "max_new_tokens": 100
        }
        
        with open(f"{output_dir}/model_config.json", "w") as f:
            json.dump(config, f, indent=2)
        
        print("✅ Config saved\n")
        
        # Get model size
        total_size = 0
        for root, dirs, files in os.walk(output_dir):
            for file in files:
                filepath = os.path.join(root, file)
                total_size += os.path.getsize(filepath)
        
        size_mb = total_size / (1024 * 1024)
        
        print("="*70)
        print("✅ DOWNLOAD COMPLETE!")
        print("="*70)
        print(f"\n📊 Model size: {size_mb:.1f} MB")
        print(f"📁 Location: {output_dir}")
        print("\n📦 Files created:")
        print("  • config.json")
        print("  • pytorch_model.bin (or model shards)")
        print("  • tokenizer.json")
        print("  • tokenizer_config.json")  
        print("  • model_config.json (for Android)")
        
        print("\n🚀 Next step: Integrate into Android app")
        print("   The app will load this model and run inference on-device!")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = download_and_prepare_tinyllama()
    if success:
        print("\n✅ Ready for Android integration!")
    else:
        print("\n❌ Download failed")

