"""
AI Analyzer - Analyzes Resumes and Generates Scores

This module handles:
1. Generating text embeddings (converting text to vectors)
2. Calculating ATS scores
3. Finding missing keywords
4. Generating improvement suggestions

LEARNING POINT: This is where we use AI/ML techniques like embeddings
and similarity scoring to analyze resumes.
"""

from typing import List, Dict, Set
from sentence_transformers import SentenceTransformer
import numpy as np
import re
from .nlp_processor import NLPProcessor


class AIAnalyzer:
    """
    Analyzes resumes using AI techniques
    
    CONCEPT: This class uses embeddings (text converted to numbers)
    to compare resumes with job descriptions and calculate scores.
    """
    
    def __init__(self):
        """
        Initialize AI models
        
        LEARNING: Sentence transformers convert text into vectors.
        These vectors capture the "meaning" of text, so similar
        text has similar vectors.
        """
        # Load pre-trained model for generating embeddings
        # This model was trained on millions of text examples
        print("Loading AI model... This may take a minute on first run.")
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        # This is a lightweight model good for similarity tasks
        
        self.nlp_processor = NLPProcessor()
    
    def generate_embedding(self, text: str) -> np.ndarray:
        """
        Convert text to a numerical vector (embedding)
        
        LEARNING: Embeddings are like "fingerprints" for text.
        Similar text has similar embeddings. We can compare
        embeddings to see how similar two texts are.
        
        Args:
            text: Input text
            
        Returns:
            Numerical vector representing the text
        """
        # The model converts text to a 384-dimensional vector
        embedding = self.embedding_model.encode(text, convert_to_numpy=True)
        return embedding
    
    def calculate_similarity(self, text1: str, text2: str) -> float:
        """
        Calculate how similar two texts are (0.0 to 1.0)
        
        LEARNING: We use cosine similarity - a mathematical way
        to measure how similar two vectors are.
        
        Args:
            text1: First text (e.g., resume)
            text2: Second text (e.g., job description)
            
        Returns:
            Similarity score between 0.0 and 1.0
        """
        # Generate embeddings for both texts
        embedding1 = self.generate_embedding(text1)
        embedding2 = self.generate_embedding(text2)
        
        # Calculate cosine similarity
        # This measures the angle between two vectors
        similarity = np.dot(embedding1, embedding2) / (
            np.linalg.norm(embedding1) * np.linalg.norm(embedding2)
        )
        
        # Normalize to 0-1 range
        similarity = (similarity + 1) / 2
        
        return float(similarity)
    
    def calculate_ats_score(
        self, 
        resume_text: str, 
        job_description: str = None,
        job_title: str = None
    ) -> Dict[str, any]:
        """
        Calculate ATS (Applicant Tracking System) compatibility score
        
        LEARNING: ATS systems scan resumes for keywords.
        We simulate this by:
        1. Extracting keywords from job description
        2. Checking if they appear in resume
        3. Calculating a score based on matches
        
        Args:
            resume_text: Text from resume
            job_description: Job posting text (optional)
            job_title: Job title (optional)
            
        Returns:
            Dictionary with score and breakdown
        """
        if not job_description and not job_title:
            # No job description provided - give generic score
            return self._calculate_generic_score(resume_text)
        
        # Combine job title and description
        job_text = ""
        if job_title:
            job_text += job_title + " "
        if job_description:
            job_text += job_description
        
        # Extract keywords from job description
        job_keywords = self._extract_keywords(job_text)
        resume_keywords = self._extract_keywords(resume_text)
        
        # Calculate matches
        matched_keywords = []
        missing_keywords = []
        
        for keyword, importance in job_keywords.items():
            if keyword in resume_keywords:
                matched_keywords.append(keyword)
            else:
                missing_keywords.append({
                    'keyword': keyword,
                    'importance': importance
                })
        
        # Calculate score
        total_keywords = len(job_keywords)
        matched_count = len(matched_keywords)
        
        if total_keywords == 0:
            score = 70.0  # Default score if no keywords found
        else:
            score = (matched_count / total_keywords) * 100
        
        # Use embedding similarity as additional factor
        similarity_score = self.calculate_similarity(resume_text, job_text)
        final_score = (score * 0.7) + (similarity_score * 100 * 0.3)
        
        # Ensure score is between 0 and 100
        final_score = max(0, min(100, final_score))
        
        return {
            'score': round(final_score, 1),
            'matched_keywords': matched_keywords,
            'matched_count': len(matched_keywords),
            'total_keywords': total_keywords,
            'missing_keywords': missing_keywords[:10],  # Top 10 missing
            'similarity_score': round(similarity_score * 100, 1)
        }
    
    def _extract_keywords(self, text: str) -> Dict[str, str]:
        """
        Extract important keywords from text
        
        LEARNING: We look for:
        - Technical terms (programming languages, tools)
        - Action verbs (developed, managed, created)
        - Important nouns (experience, project, team)
        """
        keywords = {}
        text_lower = text.lower()
        
        # Technical keywords (high importance)
        tech_keywords = [
            'python', 'java', 'javascript', 'react', 'angular', 'vue',
            'sql', 'mongodb', 'aws', 'docker', 'kubernetes', 'git',
            'machine learning', 'ai', 'data science', 'api', 'rest',
            'agile', 'scrum', 'ci/cd', 'devops'
        ]
        
        for keyword in tech_keywords:
            if keyword in text_lower:
                keywords[keyword] = 'high'
        
        # Action verbs (medium importance)
        action_verbs = [
            'developed', 'created', 'built', 'designed', 'implemented',
            'managed', 'led', 'improved', 'optimized', 'deployed'
        ]
        
        for verb in action_verbs:
            if verb in text_lower:
                keywords[verb] = 'medium'
        
        # Important concepts (medium importance)
        concepts = [
            'experience', 'project', 'team', 'client', 'stakeholder',
            'performance', 'scalability', 'security', 'testing'
        ]
        
        for concept in concepts:
            if concept in text_lower:
                keywords[concept] = 'medium'
        
        return keywords
    
    def _calculate_generic_score(self, resume_text: str) -> Dict[str, any]:
        """
        Calculate a generic score when no job description is provided
        
        LEARNING: We can still evaluate resume quality by checking:
        - Length and completeness
        - Presence of key sections
        - Skill diversity
        """
        score = 50.0  # Base score
        
        # Check for key sections
        sections = self.nlp_processor.extract_sections(resume_text)
        if sections['experience']:
            score += 15
        if sections['education']:
            score += 10
        if sections['skills']:
            score += 15
        if sections['summary']:
            score += 10
        
        # Check resume length (not too short, not too long)
        word_count = len(resume_text.split())
        if 200 <= word_count <= 800:
            score += 10
        elif word_count < 200:
            score -= 10
        
        return {
            'score': min(100, max(0, score)),
            'matched_keywords': [],
            'matched_count': 0,
            'total_keywords': 0,
            'missing_keywords': [],
            'similarity_score': 0
        }
    
    def generate_improvement_suggestions(
        self,
        resume_text: str,
        extracted_skills: List[Dict],
        ats_breakdown: Dict,
        job_description: str = None
    ) -> List[Dict[str, str]]:
        """
        Generate suggestions to improve the resume
        
        LEARNING: We analyze the resume and identify areas for improvement
        based on:
        - Missing keywords
        - Skill gaps
        - Formatting issues
        - Content quality
        """
        suggestions = []
        
        # Check for missing keywords
        if ats_breakdown.get('missing_keywords'):
            high_priority_missing = [
                kw for kw in ats_breakdown['missing_keywords']
                if kw.get('importance') == 'high'
            ]
            
            if high_priority_missing:
                suggestions.append({
                    'category': 'keywords',
                    'message': f"Add {len(high_priority_missing)} high-priority keywords: {', '.join([kw['keyword'] for kw in high_priority_missing[:3]])}",
                    'priority': 'high'
                })
        
        # Check skill count
        if len(extracted_skills) < 5:
            suggestions.append({
                'category': 'skills',
                'message': 'Add more technical skills to your resume. Aim for at least 8-10 relevant skills.',
                'priority': 'high'
            })
        
        # Check for summary section
        sections = self.nlp_processor.extract_sections(resume_text)
        if not sections.get('summary'):
            suggestions.append({
                'category': 'formatting',
                'message': 'Add a professional summary or objective at the top of your resume.',
                'priority': 'medium'
            })
        
        # Check resume length
        word_count = len(resume_text.split())
        if word_count < 200:
            suggestions.append({
                'category': 'content',
                'message': 'Your resume seems too short. Add more details about your experience and achievements.',
                'priority': 'high'
            })
        elif word_count > 1000:
            suggestions.append({
                'category': 'content',
                'message': 'Your resume is quite long. Consider condensing to 1-2 pages for better readability.',
                'priority': 'low'
            })
        
        # Check for quantified achievements
        if not re.search(r'\d+', resume_text):
            suggestions.append({
                'category': 'content',
                'message': 'Add numbers and metrics to quantify your achievements (e.g., "increased sales by 20%").',
                'priority': 'medium'
            })
        
        return suggestions
    
    def find_missing_keywords(
        self,
        resume_text: str,
        job_description: str
    ) -> List[Dict[str, str]]:
        """
        Find keywords in job description that are missing from resume
        
        LEARNING: This helps users understand what to add to their resume
        to better match a job posting.
        """
        job_keywords = self._extract_keywords(job_description)
        resume_keywords = self._extract_keywords(resume_text)
        
        missing = []
        for keyword, importance in job_keywords.items():
            if keyword not in resume_keywords:
                # Generate a suggestion for how to add this keyword
                suggestion = self._generate_keyword_suggestion(keyword, importance)
                missing.append({
                    'keyword': keyword,
                    'importance': importance,
                    'suggestion': suggestion
                })
        
        # Sort by importance
        priority_order = {'high': 0, 'medium': 1, 'low': 2}
        missing.sort(key=lambda x: priority_order.get(x['importance'], 3))
        
        return missing[:15]  # Return top 15 missing keywords
    
    def _generate_keyword_suggestion(self, keyword: str, importance: str) -> str:
        """Generate a suggestion for how to incorporate a missing keyword"""
        if importance == 'high':
            return f"Consider adding '{keyword}' to your skills section or mentioning it in your experience descriptions."
        else:
            return f"You may want to include '{keyword}' if it's relevant to your background."

