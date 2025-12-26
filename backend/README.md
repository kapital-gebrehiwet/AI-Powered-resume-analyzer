# Backend - Python FastAPI

## 🎯 What This Backend Does

This backend receives resume files, processes them using AI/NLP, and returns analysis results including:
- Extracted skills
- Missing keywords for job roles
- ATS (Applicant Tracking System) score
- Improvement suggestions

## 📚 Concepts You'll Learn

### 1. FastAPI Basics
- Creating REST API endpoints
- Handling file uploads
- Request/Response models

### 2. NLP Processing
- Text extraction from PDFs
- Keyword-based skill detection
- Pattern matching for technical terms
- Text preprocessing with NLTK

### 3. AI Analysis
- Text embeddings (converting text to numbers)
- Similarity scoring
- Keyword matching

## 🚀 Setup Instructions

### Step 1: Install Python Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### Step 2: Download NLTK Data

```bash
# Download NLTK data (required for text processing)
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('averaged_perceptron_tagger')"
```

**Note:** We use NLTK instead of spaCy for better Windows compatibility (no C++ compiler required).

### Step 3: Run the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

### Step 4: Test the API

Visit `http://localhost:8000/docs` to see interactive API documentation.

## 📁 File Structure Explained

- `main.py` - FastAPI app with endpoints
- `models.py` - Data structures (request/response models)
- `nlp_processor.py` - Extracts text and skills from resumes
- `ai_analyzer.py` - Analyzes resumes and generates scores

## 🔍 How It Works (Step by Step)

1. **User uploads PDF** → Backend receives file
2. **Extract text** → Convert PDF to plain text
3. **Parse resume** → Identify skills, experience, education
4. **Generate embeddings** → Convert text to numerical vectors
5. **Compare with job description** → Calculate similarity
6. **Generate score** → ATS compatibility score
7. **Suggest improvements** → Identify missing keywords
8. **Return results** → Send JSON response to mobile app

