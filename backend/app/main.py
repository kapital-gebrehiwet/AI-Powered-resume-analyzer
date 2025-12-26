"""
FastAPI Main Application

This is the entry point of our backend API.
It defines all the endpoints (URLs) that the mobile app can call.

LEARNING POINT: This file shows how to:
- Create REST API endpoints
- Handle file uploads
- Process requests and return responses
- Use dependency injection
"""

from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from typing import Optional
import io

from .models import ResumeAnalysisRequest, ResumeAnalysisResponse, Skill, MissingKeyword, ImprovementSuggestion
from .nlp_processor import NLPProcessor
from .ai_analyzer import AIAnalyzer

# Create FastAPI app instance
app = FastAPI(
    title="Resume Analyzer API",
    description="AI-powered resume analysis API",
    version="1.0.0"
)

# Enable CORS (Cross-Origin Resource Sharing)
# This allows our Flutter mobile app to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your app's domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize our processors (load models once at startup)
nlp_processor = None
ai_analyzer = None


@app.on_event("startup")
async def startup_event():
    """
    Initialize models when server starts
    
    LEARNING: We load AI models once at startup, not on every request.
    This makes the API much faster.
    """
    global nlp_processor, ai_analyzer
    print("Initializing NLP processor...")
    nlp_processor = NLPProcessor()
    print("Initializing AI analyzer...")
    ai_analyzer = AIAnalyzer()
    print("✅ Backend ready!")


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Resume Analyzer API is running!",
        "status": "healthy",
        "endpoints": {
            "analyze": "/analyze",
            "docs": "/docs"
        }
    }


@app.get("/health")
async def health_check():
    """Health check for monitoring"""
    return {"status": "healthy"}


@app.post("/analyze", response_model=ResumeAnalysisResponse)
async def analyze_resume(
    file: UploadFile = File(..., description="Resume PDF file"),
    job_description: Optional[str] = Form(None, description="Job description text"),
    job_title: Optional[str] = Form(None, description="Job title")
):
    """
    Main endpoint: Analyzes a resume PDF
    
    LEARNING: This endpoint:
    1. Receives a PDF file from the mobile app
    2. Extracts text from the PDF
    3. Processes it with NLP
    4. Analyzes it with AI
    5. Returns structured results
    
    Args:
        file: Uploaded PDF file
        job_description: Optional job description for comparison
        job_title: Optional job title
        
    Returns:
        ResumeAnalysisResponse with all analysis results
    """
    try:
        # Validate file type
        if not file.filename.endswith('.pdf'):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are supported"
            )
        
        # Read file content
        file_content = await file.read()
        pdf_file = io.BytesIO(file_content)
        
        # Step 1: Extract text from PDF
        print(f"📄 Extracting text from {file.filename}...")
        resume_text = nlp_processor.extract_text_from_pdf(pdf_file)
        
        if not resume_text or len(resume_text.strip()) < 50:
            raise HTTPException(
                status_code=400,
                detail="Could not extract sufficient text from PDF. Please ensure the PDF contains readable text."
            )
        
        # Step 2: Preprocess text
        print("🔧 Preprocessing text...")
        cleaned_text = nlp_processor.preprocess_text(resume_text)
        
        # Step 3: Extract skills
        print("🎯 Extracting skills...")
        skills_data = nlp_processor.extract_skills(cleaned_text)
        extracted_skills = [
            Skill(name=skill['name'], confidence=skill['confidence'])
            for skill in skills_data
        ]
        
        # Step 4: Calculate ATS score
        print("📊 Calculating ATS score...")
        ats_breakdown = ai_analyzer.calculate_ats_score(
            resume_text=cleaned_text,
            job_description=job_description,
            job_title=job_title
        )
        ats_score = ats_breakdown['score']
        
        # Step 5: Find missing keywords
        print("🔍 Finding missing keywords...")
        missing_keywords_data = []
        if job_description:
            missing_keywords_data = ai_analyzer.find_missing_keywords(
                resume_text=cleaned_text,
                job_description=job_description
            )
        
        missing_keywords = [
            MissingKeyword(
                keyword=kw['keyword'],
                importance=kw['importance'],
                suggestion=kw['suggestion']
            )
            for kw in missing_keywords_data
        ]
        
        # Step 6: Generate improvement suggestions
        print("💡 Generating suggestions...")
        suggestions_data = ai_analyzer.generate_improvement_suggestions(
            resume_text=cleaned_text,
            extracted_skills=skills_data,
            ats_breakdown=ats_breakdown,
            job_description=job_description
        )
        
        improvement_suggestions = [
            ImprovementSuggestion(
                category=s['category'],
                message=s['message'],
                priority=s['priority']
            )
            for s in suggestions_data
        ]
        
        # Step 7: Generate summary
        summary = _generate_summary(
            ats_score=ats_score,
            skills_count=len(extracted_skills),
            missing_keywords_count=len(missing_keywords)
        )
        
        overall_feedback = _generate_feedback(ats_score)
        
        # Return response
        return ResumeAnalysisResponse(
            extracted_skills=extracted_skills,
            total_skills_count=len(extracted_skills),
            ats_score=ats_score,
            ats_breakdown=ats_breakdown,
            missing_keywords=missing_keywords,
            missing_keywords_count=len(missing_keywords),
            improvement_suggestions=improvement_suggestions,
            summary=summary,
            overall_feedback=overall_feedback
        )
        
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing resume: {str(e)}"
        )


def _generate_summary(ats_score: float, skills_count: int, missing_keywords_count: int) -> str:
    """Generate a human-readable summary of the analysis"""
    summary_parts = []
    
    summary_parts.append(f"Your resume has an ATS compatibility score of {ats_score:.1f}/100.")
    
    if skills_count > 0:
        summary_parts.append(f"We detected {skills_count} technical skills.")
    
    if missing_keywords_count > 0:
        summary_parts.append(f"There are {missing_keywords_count} keywords from the job description that could be added.")
    
    if ats_score >= 80:
        summary_parts.append("Your resume is well-optimized for ATS systems!")
    elif ats_score >= 60:
        summary_parts.append("Your resume is decent, but there's room for improvement.")
    else:
        summary_parts.append("Your resume needs significant optimization to pass ATS filters.")
    
    return " ".join(summary_parts)


def _generate_feedback(ats_score: float) -> str:
    """Generate overall feedback based on ATS score"""
    if ats_score >= 85:
        return "Excellent! Your resume is highly optimized and should perform well with ATS systems. Keep up the great work!"
    elif ats_score >= 70:
        return "Good job! Your resume is well-structured. Consider adding a few more relevant keywords to boost your score further."
    elif ats_score >= 50:
        return "Your resume has potential but needs improvement. Focus on adding relevant keywords and quantifying your achievements."
    else:
        return "Your resume needs significant work. Review the suggestions below and add more relevant keywords, skills, and quantified achievements."

