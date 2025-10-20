#!/bin/bash
# Setup script for Termux on Samsung S25
# Run this in Termux to set up the environment

echo "🚀 Setting up On-Device Email Financial Extractor on Termux"
echo "============================================================"

# Update packages
echo "📦 Updating Termux packages..."
pkg update -y
pkg upgrade -y

# Install Python and dependencies
echo "🐍 Installing Python and build tools..."
pkg install -y python python-pip git cmake clang openssl

# Install Python packages
echo "📚 Installing Python dependencies..."
pip install --upgrade pip
pip install torch transformers accelerate sentencepiece protobuf

# Optional: Install ExecuTorch (if available)
echo "⚡ ExecuTorch setup (optional)..."
# pip install executorch

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Clone your project or copy files to Termux"
echo "2. Run lightweight demo: python demo_lightweight.py"
echo "3. For full model: python export_model.py (requires download)"
echo "4. Run full demo: python demo.py"
echo ""


