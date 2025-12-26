# 📁 Project Structure Overview

This document explains the organization of the codebase.

## Root Directory

```
AI powered smart resume analyzer/
├── backend/              # Python FastAPI backend
├── mobile/               # Flutter mobile app
├── README.md            # Main project documentation
├── SETUP_GUIDE.md       # Detailed setup instructions
├── QUICK_START.md       # Quick setup for experienced developers
├── LEARNING_CONCEPTS.md # Concepts explained for beginners
├── TESTING.md           # Testing guide
├── PROJECT_STRUCTURE.md  # This file
└── .gitignore           # Git ignore rules
```

---

## Backend Structure

```
backend/
├── app/                          # Main application code
│   ├── __init__.py              # Package marker
│   ├── main.py                  # FastAPI app & endpoints
│   ├── models.py                # Data models (Pydantic)
│   ├── nlp_processor.py         # NLP text processing
│   └── ai_analyzer.py           # AI analysis & scoring
├── requirements.txt             # Python dependencies
├── README.md                    # Backend-specific docs
├── start_server.bat             # Windows startup script
└── start_server.sh              # Mac/Linux startup script
```

### File Descriptions

**`app/main.py`**
- FastAPI application setup
- API endpoints (`/analyze`, `/health`)
- CORS configuration
- Request/response handling

**`app/models.py`**
- Pydantic models for data validation
- Request models (what client sends)
- Response models (what server returns)

**`app/nlp_processor.py`**
- PDF text extraction
- Text preprocessing
- Skills extraction
- Section identification

**`app/ai_analyzer.py`**
- Text embeddings generation
- Similarity calculation
- ATS score calculation
- Missing keywords detection
- Improvement suggestions

---

## Mobile App Structure

```
mobile/
├── lib/                          # Dart source code
│   ├── main.dart                # App entry point
│   ├── models/                  # Data models
│   │   ├── resume_analysis.dart # Analysis result model
│   │   └── user.dart            # User model
│   ├── screens/                 # UI screens
│   │   ├── login_screen.dart    # Login/signup
│   │   ├── home_screen.dart     # Main screen
│   │   ├── upload_screen.dart   # File upload
│   │   └── results_screen.dart  # Analysis results
│   └── services/                # Business logic
│       ├── auth_service.dart    # Firebase auth
│       └── api_service.dart     # Backend API calls
├── pubspec.yaml                 # Flutter dependencies
└── README.md                    # Mobile app docs
```

### File Descriptions

**`lib/main.dart`**
- App initialization
- Firebase setup
- Provider configuration
- Theme setup
- Auth wrapper (routes based on auth state)

**`lib/models/`**
- **`resume_analysis.dart`**: Matches backend response structure
- **`user.dart`**: User data model

**`lib/screens/`**
- **`login_screen.dart`**: Authentication UI
- **`home_screen.dart`**: Welcome screen with upload button
- **`upload_screen.dart`**: File picker and upload UI
- **`results_screen.dart`**: Displays analysis results beautifully

**`lib/services/`**
- **`auth_service.dart`**: Handles Firebase authentication
- **`api_service.dart`**: Makes HTTP requests to backend

---

## Data Flow

### Request Flow

```
User Action (Mobile)
    ↓
Upload Screen
    ↓
API Service (HTTP POST)
    ↓
Backend Endpoint (/analyze)
    ↓
NLP Processor (extract text)
    ↓
AI Analyzer (analyze & score)
    ↓
Response (JSON)
    ↓
Results Screen (display)
```

### Authentication Flow

```
User Login (Mobile)
    ↓
Auth Service
    ↓
Firebase Auth
    ↓
Auth State Change
    ↓
Auth Wrapper (routes to Home/Login)
```

---

## Key Technologies by File

### Backend

| File | Technologies Used |
|------|------------------|
| `main.py` | FastAPI, Pydantic, CORS |
| `nlp_processor.py` | spaCy, NLTK, PyPDF2, Regex |
| `ai_analyzer.py` | sentence-transformers, NumPy |

### Mobile

| File | Technologies Used |
|------|------------------|
| `main.dart` | Flutter, Firebase Core, Provider |
| `auth_service.dart` | Firebase Auth |
| `api_service.dart` | Dio (HTTP client) |
| `upload_screen.dart` | File Picker |
| `results_screen.dart` | Percent Indicator, Material Design |

---

## Configuration Files

### Backend

- **`requirements.txt`**: Python package versions
- **`.gitignore`**: Excludes `venv/`, `__pycache__/`, etc.

### Mobile

- **`pubspec.yaml`**: Flutter dependencies
- **`android/app/google-services.json`**: Firebase Android config (not in repo)
- **`ios/Runner/GoogleService-Info.plist`**: Firebase iOS config (not in repo)

---

## Where to Make Changes

### Adding New Skills

**File:** `backend/app/nlp_processor.py`
**Location:** `skill_keywords` dictionary
**Example:**
```python
self.skill_keywords = {
    'new_category': ['skill1', 'skill2'],
    ...
}
```

### Changing ATS Scoring

**File:** `backend/app/ai_analyzer.py`
**Location:** `calculate_ats_score()` method
**What to change:** Score calculation weights, keyword importance

### Adding New Suggestion Types

**File:** `backend/app/ai_analyzer.py`
**Location:** `generate_improvement_suggestions()` method
**What to add:** New checks and suggestion generation

### Changing UI Colors

**File:** `mobile/lib/main.dart`
**Location:** `ThemeData` in `MyApp`
**What to change:** `primarySwatch`, `colorScheme`

### Adding New Screen

1. Create file in `mobile/lib/screens/`
2. Add navigation in appropriate screen
3. Update imports

### Changing Backend URL

**File:** `mobile/lib/services/api_service.dart`
**Location:** `BASE_URL` constant

---

## Important Notes

1. **Firebase Config Files**: Not in repository (security)
   - Add `google-services.json` manually
   - Add `GoogleService-Info.plist` manually
   - Or use `flutterfire configure`

2. **Environment Variables**: Currently none, but could add:
   - Backend: API keys, model paths
   - Mobile: Backend URL (could be configurable)

3. **Virtual Environment**: Python `venv/` not in repo
   - Each developer creates their own
   - See `SETUP_GUIDE.md`

4. **Build Files**: Flutter build outputs not in repo
   - `build/`, `.dart_tool/` excluded
   - See `.gitignore`

---

## Extension Points

### Easy to Add:

1. **Resume History**
   - Store analyses in Firebase Firestore
   - Add history screen

2. **Export Results**
   - Generate PDF report
   - Share functionality

3. **Multiple Resume Comparison**
   - Compare ATS scores
   - Side-by-side view

4. **Job Description Templates**
   - Pre-filled job descriptions
   - Industry-specific templates

5. **Resume Templates**
   - Suggest resume templates
   - Format recommendations

### Medium Difficulty:

1. **User Profiles**
   - Save preferences
   - Multiple resumes per user

2. **Advanced Analytics**
   - Trends over time
   - Skill gap analysis

3. **Real-time Updates**
   - WebSocket for live analysis
   - Progress updates

### Advanced:

1. **ML Model Training**
   - Custom skill detection model
   - Industry-specific models

2. **Multi-language Support**
   - Analyze resumes in different languages
   - Translation features

---

## Best Practices

1. **Code Organization**
   - Keep related code together
   - Use clear file names
   - Add comments for complex logic

2. **Error Handling**
   - Always handle errors gracefully
   - Show user-friendly messages
   - Log errors for debugging

3. **Performance**
   - Load models once at startup
   - Cache results when possible
   - Optimize image/file sizes

4. **Security**
   - Never commit API keys
   - Validate all inputs
   - Use HTTPS in production

---

**This structure is designed to be:**
- ✅ Easy to understand
- ✅ Easy to extend
- ✅ Easy to maintain
- ✅ Beginner-friendly

