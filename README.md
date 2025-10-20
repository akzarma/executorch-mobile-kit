# On-Device Email Finance Extractor

Privacy-first financial transaction extraction from emails using ExecuTorch + TinyLlama.

## Quick Start (Termux on S25)

```bash
# Install dependencies
pkg install python cmake clang openssl git
pip install -r requirements.txt

# Export model (run once)
python export_model.py

# Run demo
python demo.py
```

## Tech Stack
- TinyLlama 1.1B (INT4 quantized)
- ExecuTorch + Qualcomm QNN
- SQLite for local storage
- Zero cloud dependencies


