#!/usr/bin/env python3
"""
Convert TinyLlama to ONNX format for REAL Android inference
This creates an actual working model that can run on device
"""

import torch
from transformers import AutoModel, AutoTokenizer
from optimum.exporters import TasksManager
from optimum.onnxruntime import ORTModelForCausalLM
import os

def convert_tinyllama():
    print("="*70)
    print("🔄 CONVERTING TINYLLAMA TO ONNX FOR REAL INFERENCE")
    print("="*70)
    
    model_name = "TinyLlama/TinyLlama-1.1B-Chat-v1.0"
    output_dir = "app/src/main/assets/onnx_model"
    
    print(f"\n📦 Source: {model_name}")
    print(f"📁 Output: {output_dir}")
    print("\n⏳ This will download and convert the model...")
    print("(Takes 10-15 minutes on first run)\n")
    
    try:
        # Export to ONNX using Optimum
        print("1️⃣ Loading and exporting model to ONNX format...")
        model = ORTModelForCausalLM.from_pretrained(
            model_name,
            export=True
        )
        
        # Save ONNX model
        os.makedirs(output_dir, exist_ok=True)
        model.save_pretrained(output_dir)
        
        # Save tokenizer
        print("2️⃣ Saving tokenizer...")
        tokenizer = AutoTokenizer.from_pretrained(model_name)
        tokenizer.save_pretrained(output_dir)
        
        print("✅ Conversion complete!\n")
        
        # Calculate size
        total_size = 0
        for root, dirs, files in os.walk(output_dir):
            for file in files:
                filepath = os.path.join(root, file)
                total_size += os.path.getsize(filepath)
        
        size_mb = total_size / (1024 * 1024)
        
        print("="*70)
        print("✅ ONNX MODEL READY FOR ANDROID!")
        print("="*70)
        print(f"\n📊 Model size: {size_mb:.1f} MB")
        print(f"📁 Location: {output_dir}")
        print("\n📦 Files created:")
        for file in sorted(os.listdir(output_dir)):
            filepath = os.path.join(output_dir, file)
            if os.path.isfile(filepath):
                file_size = os.path.getsize(filepath) / (1024 * 1024)
                print(f"  • {file} ({file_size:.1f} MB)")
        
        print("\n🚀 This is a REAL working model!")
        print("   The Android app will load this and run actual inference.")
        print("   No more simulation or rule-based extraction!")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = convert_tinyllama()
    if success:
        print("\n✅ Ready to integrate into Android app!")
        print("   Rebuild the app and it will use real ML inference!")
    else:
        print("\n❌ Conversion failed")

