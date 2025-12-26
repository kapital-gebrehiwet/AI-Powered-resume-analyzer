# AI-Powered Smart Resume Analyzer

A comprehensive mobile application that uses AI to analyze resumes, providing skills extraction, ATS scoring, and improvement suggestions.

## 📋 Project Overview

This project demonstrates:
- **AI/ML**: NLP for resume parsing, text embeddings, and similarity scoring
- **Mobile Development**: Flutter cross-platform app
- **Backend**: Python FastAPI with AI processing
- **Cloud Services**: Firebase Authentication & Storage
- **Real-world Application**: Solving actual hiring/recruitment problems

## 🏗️ Project Structure

```
AI powered smart resume analyzer/
├── backend/              # Python FastAPI backend
│   ├── app/
│   │   ├── main.py      # FastAPI application
│   │   ├── models.py    # Data models
│   │   ├── nlp_processor.py  # NLP processing logic
│   │   └── ai_analyzer.py   # AI analysis engine
│   ├── requirements.txt
│   └── README.md
├── mobile/               # Flutter mobile app
│   ├── lib/
│   │   ├── main.dart
│   │   ├── screens/
│   │   ├── services/
│   │   └── models/
│   └── pubspec.yaml
└── README.md
```

## 🚀 Quick Start

**For detailed step-by-step instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)**

**For quick setup, see [QUICK_START.md](QUICK_START.md)**

### Prerequisites
- Python 3.8+ installed
- Flutter SDK installed (3.0+)
- Firebase account (free tier works)
- Basic understanding of Python and Dart

### Quick Setup Summary

1. **Backend:** Install dependencies, download NLP models, run server
2. **Firebase:** Create project, enable Auth & Storage, configure Flutter
3. **Mobile:** Install dependencies, configure Firebase, run app

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for complete instructions.

## 📚 Learning Path

### For Beginners:

1. **Start with Backend** - Understand how AI processes text
2. **Learn NLP Basics** - See how resumes are parsed
3. **Explore API Design** - Learn REST endpoints
4. **Mobile Integration** - Connect app to backend
5. **UI/UX Design** - Create beautiful result displays

## 🔧 Key Technologies Explained

### NLP (Natural Language Processing)
- **Purpose**: Extract meaningful information from resume text
- **What it does**: Identifies skills, experience, education
- **How**: Uses libraries like `spacy`, `nltk` to parse and understand text

### Embeddings
- **Purpose**: Convert text into numbers (vectors) that AI can understand
- **What it does**: Creates mathematical representations of words/phrases
- **How**: Uses pre-trained models to generate vectors

### ATS (Applicant Tracking System) Score
- **Purpose**: Measures how well a resume matches job requirements
- **What it does**: Compares resume keywords with job description keywords
- **How**: Uses similarity scoring between embeddings

## 📖 Next Steps

Follow the numbered steps in each component's README for detailed implementation.

