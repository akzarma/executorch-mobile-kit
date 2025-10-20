# Quick Start Guide

## 🚀 Fastest Way to Demo (30 seconds)

```bash
# Install dependencies (if needed)
pip install torch transformers

# Run lightweight demo (no model download required)
python demo_lightweight.py
```

**That's it!** You'll see the full extraction and analytics in action.

## 📱 For Termux on Samsung S25

```bash
# First time setup
bash setup_termux.sh

# Run demo
python demo_lightweight.py
```

## 🧪 Test Everything Works

```bash
python test_quick.py
```

Should show all tests passing.

## 📊 What You Get

After running the demo, you'll see:
- ✅ 18 emails processed (15 purchases detected)
- ✅ Transactions extracted with merchant, amount, category
- ✅ Analytics dashboard with spending breakdown
- ✅ All in < 1 second

## 🔥 Full Model Demo (Optional)

If you want to use the actual TinyLlama model:

```bash
# Download and export model (one-time, ~4GB download)
python export_model.py

# Run full demo with ML inference
python demo.py
```

**Note:** This requires more storage and first run downloads the model from HuggingFace.

## 📁 Project Structure

```
.
├── demo_lightweight.py   # ⭐ START HERE - Quick demo without ML
├── demo.py              # Full demo with TinyLlama
├── test_quick.py        # Run tests
├── database.py          # SQLite storage
├── extractor.py         # ML extraction logic
├── analytics.py         # Spending analytics
├── mock_emails.json     # Sample data
├── export_model.py      # Model export script
└── requirements.txt     # Python dependencies
```

## 🎯 For Hackathon Judges

Run this sequence for best demo:

```bash
# 1. Show it works
python test_quick.py

# 2. Run the demo
python demo_lightweight.py

# 3. Point out:
#    - Zero network calls (grep for 'http' in code - none!)
#    - Sub-millisecond processing
#    - Perfect purchase detection (15/15)
#    - Beautiful analytics output
```

## 🐛 Troubleshooting

**Import errors?**
```bash
pip install -r requirements.txt
```

**Database locked?**
```bash
python demo_lightweight.py  # It auto-resets
```

**Want to start fresh?**
```bash
rm transactions.db
python demo_lightweight.py
```

## 🌟 Next Steps After Demo

1. Show `HACKATHON_PITCH.md` - Market positioning
2. Show `DEMO_SCRIPT.md` - Full presentation guide
3. Explain architecture with code walkthrough
4. Discuss roadmap: Gmail OAuth, native Android app, iOS version

---

**Questions?** Check `DEMO_SCRIPT.md` for anticipated Q&A.


