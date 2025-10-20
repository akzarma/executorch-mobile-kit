# Converting TinyLlama to ONNX for Real Android Inference

## Problem
SafeTensors format (2.1GB) cannot be loaded directly in Android without complex setup.

## Solution
Convert to ONNX format which has native Android support via ONNX Runtime.

## Steps (Run on Mac)

### 1. Install Dependencies
```bash
pip install onnx onnxruntime optimum torch transformers
```

### 2. Convert Model
```bash
cd /Users/akshay/Documents/MyProjects/idk
python convert_to_onnx.py
```

### 3. Quantize for Mobile
```bash
python quantize_onnx.py
```

This will create a quantized INT4 model (~600MB) that actually runs on Android with ONNX Runtime.

## Why ONNX?
- ✅ Native Android support (Microsoft ONNX Runtime)
- ✅ Hardware acceleration on Qualcomm
- ✅ Proven to work on real devices
- ✅ No custom native code needed
- ✅ Production-ready

