# Flutter Mobile App

## 🎯 What This App Does

This Flutter mobile app allows users to:
1. **Sign up/Login** using Firebase Authentication
2. **Upload their resume** (PDF format)
3. **View AI analysis results** including:
   - Extracted skills
   - ATS score
   - Missing keywords
   - Improvement suggestions

## 📚 Concepts You'll Learn

### 1. Flutter Basics
- Widget tree and composition
- State management with Provider
- Navigation between screens
- File picking and uploads

### 2. Firebase Integration
- Authentication (email/password)
- Storage for files
- User session management

### 3. API Integration
- Making HTTP requests
- Handling async operations
- Error handling
- Loading states

## 🚀 Setup Instructions

### Step 1: Install Flutter

If you haven't already:
1. Download Flutter from [flutter.dev](https://flutter.dev)
2. Extract and add to PATH
3. Run `flutter doctor` to check setup

### Step 2: Setup Firebase

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project (or use existing)
3. Add Android app:
   - Package name: `com.example.resume_analyzer`
   - Download `google-services.json`
   - Place in `android/app/`
4. Add iOS app (if developing for iOS):
   - Download `GoogleService-Info.plist`
   - Place in `ios/Runner/`
5. Enable Authentication:
   - Go to Authentication → Sign-in method
   - Enable Email/Password
6. Enable Storage:
   - Go to Storage
   - Create bucket (start in test mode for development)

### Step 3: Install Dependencies

```bash
cd mobile
flutter pub get
```

### Step 4: Configure Firebase

Run this command to generate Firebase configuration:
```bash
flutterfire configure
```

Or manually:
- Copy `google-services.json` to `android/app/`
- Copy `GoogleService-Info.plist` to `ios/Runner/`

### Step 5: Update Backend URL

In `lib/services/api_service.dart`, update the `BASE_URL`:
```dart
static const String BASE_URL = 'http://YOUR_IP:8000';
// For Android emulator, use: http://10.0.2.2:8000
// For iOS simulator, use: http://localhost:8000
// For physical device, use your computer's IP: http://192.168.x.x:8000
```

### Step 6: Run the App

```bash
flutter run
```

## 📁 Project Structure

```
lib/
├── main.dart              # App entry point
├── models/                # Data models
│   ├── resume_analysis.dart
│   └── user.dart
├── screens/               # UI screens
│   ├── login_screen.dart
│   ├── home_screen.dart
│   ├── upload_screen.dart
│   └── results_screen.dart
├── services/              # Business logic
│   ├── auth_service.dart
│   ├── api_service.dart
│   └── storage_service.dart
└── widgets/               # Reusable widgets
    ├── skill_card.dart
    └── score_indicator.dart
```

## 🔍 How It Works

1. **User logs in** → Firebase Auth verifies credentials
2. **User uploads PDF** → File picker selects file
3. **File sent to backend** → HTTP POST request with PDF
4. **Backend processes** → AI analyzes resume
5. **Results displayed** → Beautiful UI shows analysis
6. **User reviews** → Can see skills, score, suggestions

## 🎨 UI Features

- Modern Material Design
- Smooth animations
- Loading indicators
- Error handling with user-friendly messages
- Responsive layout

