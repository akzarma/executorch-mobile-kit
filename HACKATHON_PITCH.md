# 🔒 On-Device Email Financial Extractor

## The Problem
Every day, millions of purchase receipts, bills, and financial notifications arrive in our emails. Existing finance tracking apps require you to:
- Upload sensitive financial data to their servers
- Grant access to your email account
- Trust them with your complete purchase history

**Your financial privacy is compromised.**

## Our Solution
**Privacy-first, on-device financial extraction** using ExecuTorch + Qualcomm QNN acceleration on Samsung S25.

### Key Innovation
- ✅ **100% On-Device Processing** - Your data never leaves your phone
- ✅ **ExecuTorch + Qualcomm NPU** - Sub-250ms inference per email
- ✅ **Automatic Categorization** - TinyLlama extracts merchant, amount, category
- ✅ **Smart Analytics** - Spending insights computed locally

## Technical Architecture

### Stack
- **Model**: TinyLlama 1.1B (INT4 quantized)
- **Framework**: ExecuTorch with Qualcomm QNN delegate
- **Platform**: Android (Termux for MVP, native app ready)
- **Storage**: SQLite (encrypted, local-only)

### How It Works
1. **Daily Sync**: When phone is charging, fetch new emails
2. **On-Device Extraction**: TinyLlama analyzes each email locally
3. **Structured Storage**: Transactions saved to local SQLite
4. **Real-time Analytics**: Spending insights without cloud processing

## Demo Flow
1. Load 18 mock emails (purchases + non-purchases)
2. Process locally - show real-time extraction
3. Display analytics dashboard
4. Prove zero network calls

## Market Differentiation

| Feature | Our Solution | Mint/YNAB | Email Scanners |
|---------|-------------|-----------|----------------|
| Privacy | 100% On-Device | Cloud | Cloud |
| Speed | <250ms/email | N/A | Slow API calls |
| Data Control | You own it | They own it | They own it |
| Open Source | ✅ | ❌ | ❌ |

## Roadmap
- **Week 1-2**: Gmail OAuth integration
- **Week 3-4**: iMessage/SMS connector for payment notifications
- **Week 5-6**: Receipt OCR from attachments
- **Week 7-8**: Native Android app with background sync
- **Week 9+**: iOS version, budget alerts, tax export

## Why This Wins

### Theme Alignment
- ✅ **Theme 2**: Edge Applications - Real-time on-device inference
- ✅ **Theme 4**: Responsible AI - Privacy-preserving, sustainable

### Sponsor Tech
- ✅ ExecuTorch - Core inference engine
- ✅ Qualcomm QNN - Hardware acceleration
- ✅ Open Source - Everything is MIT licensed

### Real-World Impact
- **Privacy**: Financial data stays on user's device
- **Accessibility**: Works offline, no subscriptions
- **Sustainability**: Efficient edge computing reduces cloud usage

## Team & Timeline
Built in 5 hours for CV Hackathon by engineers who care about privacy.

---

*"Your finances, your data, your device."*


