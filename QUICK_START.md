# ⚡ Quick Start Guide

For experienced developers who want to get started quickly.

## Backend (5 minutes)

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Test: Visit `http://localhost:8000/docs`

## Firebase (5 minutes)

1. Create project at [Firebase Console](https://console.firebase.google.com/)
2. Enable Authentication → Email/Password
3. Enable Storage → Test mode
4. Add Android app → Download `google-services.json`
5. Run: `flutterfire configure` (in mobile directory)

## Mobile App (5 minutes)

```bash
cd mobile
flutter pub get
flutterfire configure  # Configure Firebase
# Update BASE_URL in lib/services/api_service.dart if needed
flutter run
```

## Test Flow

1. Sign up in app
2. Upload a PDF resume
3. View analysis results

**Done!** For detailed setup, see [SETUP_GUIDE.md](SETUP_GUIDE.md)

