# 🚀 Complete Setup Guide - Step by Step

This guide will walk you through setting up the entire project from scratch. Follow each step carefully.

## 📋 Prerequisites Checklist

Before starting, make sure you have:

- [ ] Python 3.8 or higher installed
- [ ] Flutter SDK installed (version 3.0+)
- [ ] A code editor (VS Code recommended)
- [ ] Git installed
- [ ] A Firebase account (free tier works)

---

## Part 1: Backend Setup (Python FastAPI)

### Step 1.1: Navigate to Backend Directory

```bash
cd backend
```

### Step 1.2: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 1.3: Install Python Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI (web framework)
- NLTK (NLP library - no C++ compiler needed!)
- sentence-transformers (AI embeddings)
- PyPDF2 (PDF parsing)
- And other dependencies

### Step 1.4: Download NLTK Data

**Download NLTK data (required for text processing):**
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('averaged_perceptron_tagger')"
```

**Note:** We use NLTK instead of spaCy for better Windows compatibility. No C++ compiler needed!

### Step 1.5: Test the Backend

Start the server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
✅ Backend ready!
```

**Test it:**
1. Open browser: `http://localhost:8000`
2. You should see: `{"message": "Resume Analyzer API is running!"}`
3. Visit: `http://localhost:8000/docs` to see API documentation

**✅ Backend is ready!** Keep this terminal running.

---

## Part 2: Firebase Setup

### Step 2.1: Create Firebase Project

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Click "Add project" or "Create a project"
3. Enter project name: `resume-analyzer` (or any name)
4. Disable Google Analytics (optional, for simplicity)
5. Click "Create project"

### Step 2.2: Enable Authentication

1. In Firebase Console, click "Authentication" in left menu
2. Click "Get started"
3. Go to "Sign-in method" tab
4. Click "Email/Password"
5. Enable it and click "Save"

### Step 2.3: Enable Storage

1. Click "Storage" in left menu
2. Click "Get started"
3. Choose "Start in test mode" (for development)
4. Select a location (choose closest to you)
5. Click "Done"

### Step 2.4: Add Android App to Firebase

1. In Firebase Console, click the gear icon ⚙️ → "Project settings"
2. Scroll down to "Your apps"
3. Click Android icon
4. Enter package name: `com.example.resume_analyzer`
5. App nickname: `Resume Analyzer Android` (optional)
6. Click "Register app"
7. Download `google-services.json`
8. **Save this file - you'll need it later**

### Step 2.5: Add iOS App to Firebase (Optional - if developing for iOS)

1. Click iOS icon in "Your apps"
2. Enter bundle ID: `com.example.resumeAnalyzer`
3. Download `GoogleService-Info.plist`
4. **Save this file - you'll need it later**

**✅ Firebase is configured!**

---

## Part 3: Flutter Mobile App Setup

### Step 3.1: Navigate to Mobile Directory

Open a **new terminal** (keep backend running):
```bash
cd mobile
```

### Step 3.2: Install Flutter Dependencies

```bash
flutter pub get
```

This installs all packages from `pubspec.yaml`.

### Step 3.3: Configure Firebase for Flutter

**Option A: Using FlutterFire CLI (Recommended)**

1. Install FlutterFire CLI:
```bash
dart pub global activate flutterfire_cli
```

2. Configure Firebase:
```bash
flutterfire configure
```

3. Follow prompts:
   - Select your Firebase project
   - Select platforms (Android, iOS)
   - It will automatically configure everything!

**Option B: Manual Configuration**

**For Android:**
1. Copy `google-services.json` (from Step 2.4) to:
   ```
   mobile/android/app/google-services.json
   ```

2. Edit `mobile/android/build.gradle`:
   - Add to `dependencies`:
     ```gradle
     classpath 'com.google.gms:google-services:4.4.0'
     ```

3. Edit `mobile/android/app/build.gradle`:
   - Add at the bottom:
     ```gradle
     apply plugin: 'com.google.gms.google-services'
     ```

**For iOS (if developing for iOS):**
1. Copy `GoogleService-Info.plist` to:
   ```
   mobile/ios/Runner/GoogleService-Info.plist
   ```

### Step 3.4: Update Backend URL

**Important:** Update the backend URL in the mobile app.

1. Open: `mobile/lib/services/api_service.dart`
2. Find this line:
   ```dart
   static const String BASE_URL = 'http://10.0.2.2:8000';
   ```
3. Update based on your setup:
   - **Android Emulator**: `http://10.0.2.2:8000` (already set)
   - **iOS Simulator**: `http://localhost:8000`
   - **Physical Device**: `http://YOUR_COMPUTER_IP:8000`
     - Find your IP: 
       - Windows: `ipconfig` (look for IPv4)
       - Mac/Linux: `ifconfig` or `ip addr`

### Step 3.5: Fix Firebase Initialization (if needed)

If you get Firebase errors, you may need to generate `firebase_options.dart`:

1. Run: `flutterfire configure` (if you haven't already)
2. Or manually create `mobile/lib/firebase_options.dart` (see Firebase docs)

### Step 3.6: Run the App

**For Android:**
```bash
flutter run
```

**For specific device:**
```bash
flutter devices  # List available devices
flutter run -d <device-id>
```

**✅ Mobile app should launch!**

---

## Part 4: Testing the Complete Flow

### Step 4.1: Test Backend

1. Backend should be running on `http://localhost:8000`
2. Visit `http://localhost:8000/docs`
3. Try the `/analyze` endpoint with a test PDF

### Step 4.2: Test Mobile App

1. **Sign Up:**
   - Open the app
   - Click "Sign Up"
   - Enter email and password
   - Create account

2. **Upload Resume:**
   - Click "Upload Resume"
   - Select a PDF file
   - (Optional) Enter job title and description
   - Click "Analyze Resume"

3. **View Results:**
   - Wait for analysis (may take 10-30 seconds)
   - View ATS score, skills, suggestions

---

## 🐛 Troubleshooting

### Backend Issues

**Problem:** `NLTK data not found`
- **Solution:** Run the NLTK download command from Step 1.4

**Problem:** `ModuleNotFoundError`
- **Solution:** Make sure virtual environment is activated and run `pip install -r requirements.txt`

**Problem:** Port 8000 already in use
- **Solution:** Change port: `uvicorn app.main:app --reload --port 8001`

### Firebase Issues

**Problem:** Firebase not initialized
- **Solution:** Run `flutterfire configure` or manually add Firebase config files

**Problem:** Authentication not working
- **Solution:** Check that Email/Password is enabled in Firebase Console

### Mobile App Issues

**Problem:** Can't connect to backend
- **Solution:** 
  - Check backend is running
  - Verify URL in `api_service.dart`
  - For physical device, ensure phone and computer are on same network

**Problem:** File picker not working
- **Solution:** Check app permissions in device settings

**Problem:** Build errors
- **Solution:** 
  - Run `flutter clean`
  - Run `flutter pub get`
  - Check Flutter version: `flutter --version` (should be 3.0+)

---

## 📚 Next Steps

1. **Customize the App:**
   - Change colors in `main.dart`
   - Add your logo
   - Customize UI

2. **Improve AI Analysis:**
   - Add more skill keywords in `nlp_processor.py`
   - Fine-tune ATS scoring in `ai_analyzer.py`
   - Add more suggestion categories

3. **Add Features:**
   - Save analysis history
   - Export results as PDF
   - Compare multiple resumes
   - Job description templates

4. **Deploy:**
   - Backend: Deploy to Heroku, AWS, or Railway
   - Mobile: Publish to Google Play / App Store

---

## 🎓 Learning Resources

- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **Flutter Docs:** https://flutter.dev/docs
- **Firebase Docs:** https://firebase.google.com/docs
- **NLP Basics:** https://spacy.io/usage/spacy-101

---

## ✅ Checklist

Before considering the project complete:

- [ ] Backend runs without errors
- [ ] Can upload PDF and get analysis
- [ ] Firebase authentication works
- [ ] Mobile app connects to backend
- [ ] Results display correctly
- [ ] No console errors

**Congratulations! You've built an AI-powered resume analyzer! 🎉**

