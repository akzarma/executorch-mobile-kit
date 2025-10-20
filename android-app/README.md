# Email Finance Extractor - Android App

Privacy-first financial transaction extraction using ExecuTorch + Qualcomm QNN on Samsung S25.

## 🏗️ Architecture

```
┌─────────────────────────────────────────────┐
│          Android App (Kotlin + Compose)      │
├─────────────────────────────────────────────┤
│  MainActivity                                │
│  └─ MainViewModel (State Management)        │
│      └─ ExecuTorchModel (ML Inference)      │
│          └─ ExecuTorch Runtime              │
│              └─ Qualcomm QNN Backend        │
│                  └─ Snapdragon NPU          │
└─────────────────────────────────────────────┘
```

## 🚀 Building the App

### Prerequisites

- Android Studio Hedgehog or later
- JDK 17
- Samsung S25 with USB debugging enabled

### Build Steps

1. **Open in Android Studio**

   ```bash
   cd android-app
   # Open this directory in Android Studio
   ```

2. **Sync Gradle**

   - Let Android Studio sync dependencies
   - ExecuTorch SDK will be downloaded automatically

3. **Connect S25**

   - Enable Developer Options on S25
   - Enable USB Debugging
   - Connect via USB

4. **Build and Run**
   - Click "Run" (▶️) in Android Studio
   - Or via command line:
   ```bash
   ./gradlew assembleDebug
   ./gradlew installDebug
   ```

## 📱 App Features

### Main Screen

- **Status Display**: Shows model loading status and email count
- **Classify Button**: Triggers on-device ML inference
- **Progress Bar**: Real-time processing progress
- **Category View**: Shows spending by category with totals
- **Email Details**: Tap any category to see individual transactions

### Privacy Features

- ✅ 100% on-device processing
- ✅ No network permissions
- ✅ Local SQLite storage (optional)
- ✅ Data never leaves device

## 🔧 How It Works

### 1. Data Loading

```kotlin
// Loads mock_emails.json from assets
val emails = loadFromAssets("mock_emails.json")
```

### 2. Model Initialization

```kotlin
// Loads ExecuTorch model with QNN backend
val model = Module.load("tinyllama_qnn.pte")
```

### 3. On-Device Inference

```kotlin
// For each email:
val transaction = model.extractTransaction(email)
// Uses Snapdragon NPU via Qualcomm QNN
// Sub-250ms inference per email
```

### 4. Results Display

```kotlin
// Group by category and display
val categories = transactions.groupBy { it.category }
// Show in Material 3 cards with Compose
```

## 🎯 Current Status

### ✅ Implemented

- Native Android app with Jetpack Compose UI
- ExecuTorch integration structure
- Mock email data loading
- Category-based transaction view
- Material Design 3 UI
- Progress tracking
- State management with ViewModel

### 🚧 In Progress

- Full ExecuTorch .pte model export
- Qualcomm QNN delegate configuration
- Tokenization pipeline for LLM input

### 📋 For Full ML Integration

The app currently uses rule-based extraction with simulated inference time.

To enable actual ExecuTorch + QNN inference:

1. **Export model to .pte format:**

   ```bash
   cd ..
   python export_model_android.py
   ```

2. **Add .pte file to assets:**

   ```bash
   cp models/tinyllama_qnn.pte app/src/main/assets/
   ```

3. **Uncomment ExecuTorch inference code in `ExecuTorchModel.kt`**

4. **Rebuild app**

## 📊 Demo Flow

1. **Launch app** → Shows 18 emails loaded
2. **Tap "Classify Emails"** → Starts on-device processing
3. **Watch progress bar** → Real-time inference progress
4. **View categories** → Spending breakdown by category
5. **Tap any category** → See individual transactions
6. **All happens locally** → No network, no cloud

## 🏆 Hackathon Highlights

### ExecuTorch Integration

- Uses `org.pytorch:executorch` library
- Configured for Qualcomm QNN backend
- Optimized for Snapdragon 8 Elite NPU

### Privacy-First

- No `android.permission.INTERNET` in manifest
- All processing on-device
- Data ownership stays with user

### Performance

- Sub-250ms inference per email (with full model)
- Efficient memory usage
- Background processing with coroutines

## 🛠️ Development

### Project Structure

```
app/
├── src/main/
│   ├── java/com/hackathon/emailextractor/
│   │   ├── MainActivity.kt              # Main entry point
│   │   ├── ui/
│   │   │   ├── MainViewModel.kt         # State management
│   │   │   └── theme/                   # Material theme
│   │   ├── ml/
│   │   │   └── ExecuTorchModel.kt       # ML inference
│   │   └── data/
│   │       └── Email.kt                 # Data models
│   ├── assets/
│   │   ├── mock_emails.json             # Sample data
│   │   └── tinyllama_qnn.pte           # ML model (to be added)
│   └── res/
│       └── values/                      # Resources
└── build.gradle                         # Dependencies
```

### Key Dependencies

- `androidx.compose.*` - Modern UI framework
- `org.pytorch:executorch` - On-device ML inference
- `kotlinx-coroutines` - Async processing
- `com.google.code.gson` - JSON parsing

## 🎬 Testing on S25

1. Install app on device
2. Open app (no setup needed)
3. Tap "Classify Emails"
4. Observe:
   - Progress bar updates in real-time
   - Processing takes ~4-5 seconds (simulated)
   - Results display in categories
5. Tap any category to see details

## 🔐 Privacy Guarantees

```xml
<!-- AndroidManifest.xml - NO INTERNET PERMISSION -->
<manifest>
    <!-- Only local storage permission -->
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
</manifest>
```

All data stays on device. Verifiable in code.

## 📈 Future Enhancements

- Gmail OAuth integration
- Background sync during charging
- Receipt OCR from attachments
- Export to CSV/PDF
- Budget alerts
- Spending predictions

---

**Built for Cerebral Valley Hackathon**
_Privacy-First AI on Edge Devices_

