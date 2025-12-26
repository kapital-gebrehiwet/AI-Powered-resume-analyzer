"""
NLP Processor - Extracts and Processes Text from Resumes

This module handles:
1. Extracting text from PDF files
2. Preprocessing text (cleaning, normalizing)
3. Extracting skills using NLP
4. Identifying key sections (experience, education, etc.)

LEARNING POINT: This is where we use Natural Language Processing
to understand the resume content.
"""

import re
import PyPDF2
from typing import List, Dict, Set
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.tag import pos_tag
import nltk

# Download NLTK data if not already downloaded
# Note: Newer NLTK versions use 'punkt_tab' instead of 'punkt'
try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    try:
        nltk.download('punkt_tab', quiet=True)
    except:
        # Fallback to old punkt if punkt_tab fails
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)


class NLPProcessor:
    """
    Processes resumes using NLP techniques
    
    CONCEPT: This class encapsulates all NLP operations
    so we can reuse them across the application.
    """
    
    def __init__(self):
        """
        Initialize NLP processor
        
        LEARNING: We use NLTK for text processing instead of spaCy.
        This works without requiring C++ compilers on Windows.
        """
        # Download required NLTK data
        # Note: Newer NLTK versions use 'punkt_tab' instead of 'punkt'
        try:
            nltk.data.find('tokenizers/punkt_tab')
        except LookupError:
            try:
                nltk.download('punkt_tab', quiet=True)
            except:
                # Fallback to old punkt if punkt_tab fails
                try:
                    nltk.data.find('tokenizers/punkt')
                except LookupError:
                    nltk.download('punkt', quiet=True)
        
        try:
            nltk.data.find('taggers/averaged_perceptron_tagger')
        except LookupError:
            nltk.download('averaged_perceptron_tagger', quiet=True)
        
        # Common skill keywords (we'll expand this)
        self.skill_keywords = {
            'programming': ['python', 'java', 'javascript', 'c++', 'c#', 'go', 'rust', 'swift', 'kotlin'],
            'web': ['html', 'css', 'react', 'angular', 'vue', 'node.js', 'django', 'flask'],
            'database': ['sql', 'mysql', 'postgresql', 'mongodb', 'redis'],
            'cloud': ['aws', 'azure', 'gcp', 'docker', 'kubernetes'],
            'tools': ['git', 'jenkins', 'jira', 'agile', 'scrum'],
            'ai_ml': ['machine learning', 'deep learning', 'tensorflow', 'pytorch', 'nlp'],
        }
        
        # Stop words - common words we ignore (the, a, an, etc.)
        try:
            self.stop_words = set(stopwords.words('english'))
        except LookupError:
            nltk.download('stopwords', quiet=True)
            self.stop_words = set(stopwords.words('english'))
    
    def extract_text_from_pdf(self, pdf_file) -> str:
        """
        Extract text from PDF file
        
        LEARNING: PDFs are binary files, we need special libraries
        to read them. PyPDF2 helps us extract text.
        
        Args:
            pdf_file: File object (uploaded PDF)
            
        Returns:
            Extracted text as string
        """
        text = ""
        try:
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            # Read each page
            for page_num in range(len(pdf_reader.pages)):
                page = pdf_reader.pages[page_num]
                text += page.extract_text() + "\n"
            
            return text.strip()
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    def preprocess_text(self, text: str) -> str:
        """
        Clean and normalize text
        
        LEARNING: Real-world text is messy. We need to:
        - Remove extra whitespace
        - Normalize case
        - Remove special characters (sometimes)
        
        Args:
            text: Raw text from resume
            
        Returns:
            Cleaned text
        """
        # Convert to lowercase for consistency
        text = text.lower()
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep spaces and basic punctuation
        text = re.sub(r'[^\w\s\.\,\;]', ' ', text)
        
        return text.strip()
    
    def extract_skills(self, text: str) -> List[Dict[str, any]]:
        """
        Extract skills from resume text
        
        LEARNING: We use multiple techniques:
        1. Keyword matching (looking for known skills)
        2. Named Entity Recognition (NER) - AI identifies entities
        3. Pattern matching (looking for skill-like phrases)
        
        Args:
            text: Resume text
            
        Returns:
            List of skills with confidence scores
        """
        skills_found = []
        text_lower = text.lower()
        
        # Method 1: Keyword matching
        # Look for known skill keywords in the text
        for category, keywords in self.skill_keywords.items():
            for keyword in keywords:
                if keyword.lower() in text_lower:
                    # Calculate confidence based on context
                    confidence = self._calculate_skill_confidence(text, keyword)
                    skills_found.append({
                        'name': keyword.title(),
                        'confidence': confidence,
                        'category': category
                    })
        
        # Method 2: Pattern-based skill detection using NLTK
        # Look for capitalized words/phrases that might be technologies
        # This is a simpler alternative to spaCy's NER
        sentences = sent_tokenize(text)
        for sentence in sentences:
            # Tokenize and tag parts of speech
            try:
                tokens = word_tokenize(sentence)
                tagged = pos_tag(tokens)
                
                # Look for proper nouns (NNP) that might be technologies
                # Check for patterns like "React", "Node.js", etc.
                for i, (word, pos) in enumerate(tagged):
                    if pos == 'NNP' and len(word) > 2:  # Proper noun, at least 3 chars
                        word_lower = word.lower()
                        # Check if it looks like a technology
                        if self._is_likely_skill(word):
                            # Avoid duplicates
                            if not any(s['name'].lower() == word_lower for s in skills_found):
                                skills_found.append({
                                    'name': word.title(),
                                    'confidence': 0.6,
                                    'category': 'detected'
                                })
            except Exception:
                # If NLTK tagging fails, continue
                continue
        
        # Remove duplicates (keep highest confidence)
        unique_skills = {}
        for skill in skills_found:
            name = skill['name'].lower()
            if name not in unique_skills or skill['confidence'] > unique_skills[name]['confidence']:
                unique_skills[name] = skill
        
        return list(unique_skills.values())
    
    def _calculate_skill_confidence(self, text: str, skill: str) -> float:
        """
        Calculate how confident we are that this is actually a skill
        
        LEARNING: Context matters! If "python" appears near "experience"
        or "proficient", it's more likely to be a skill.
        """
        skill_lower = skill.lower()
        text_lower = text.lower()
        
        # Find position of skill in text
        if skill_lower not in text_lower:
            return 0.0
        
        # Look for skill-related context words
        context_words = ['experience', 'proficient', 'skilled', 'expert', 'knowledge',
                        'familiar', 'worked', 'developed', 'built', 'created']
        
        # Find sentences containing the skill
        sentences = sent_tokenize(text)
        relevant_sentences = [s for s in sentences if skill_lower in s.lower()]
        
        if not relevant_sentences:
            return 0.5  # Skill found but no context
        
        # Check if context words appear near the skill
        for sentence in relevant_sentences:
            sentence_lower = sentence.lower()
            for context in context_words:
                if context in sentence_lower:
                    return 0.9  # High confidence
        
        return 0.6  # Medium confidence
    
    def _is_likely_skill(self, text: str) -> bool:
        """Check if a word/phrase is likely a technical skill"""
        # Simple heuristic: if it's short and contains tech-like patterns
        if len(text.split()) > 3:
            return False
        
        tech_patterns = ['js', 'jsx', 'api', 'sdk', 'ide', 'os', 'ui', 'ux']
        text_lower = text.lower()
        
        for pattern in tech_patterns:
            if pattern in text_lower:
                return True
        
        return False
    
    def extract_sections(self, text: str) -> Dict[str, str]:
        """
        Identify different sections of the resume
        
        LEARNING: Resumes have structure. We try to identify:
        - Experience/Work History
        - Education
        - Skills
        - Summary/Objective
        
        Args:
            text: Resume text
            
        Returns:
            Dictionary with section names and content
        """
        sections = {
            'experience': '',
            'education': '',
            'skills': '',
            'summary': ''
        }
        
        # Common section headers
        section_patterns = {
            'experience': r'(experience|work history|employment|professional experience)',
            'education': r'(education|academic|qualifications|degree)',
            'skills': r'(skills|technical skills|competencies)',
            'summary': r'(summary|objective|profile|about)'
        }
        
        lines = text.split('\n')
        current_section = None
        
        for i, line in enumerate(lines):
            line_lower = line.lower().strip()
            
            # Check if this line is a section header
            for section_name, pattern in section_patterns.items():
                if re.search(pattern, line_lower) and len(line.split()) < 5:
                    current_section = section_name
                    break
            
            # Add line to current section
            if current_section and line.strip():
                sections[current_section] += line + '\n'
        
        return sections

