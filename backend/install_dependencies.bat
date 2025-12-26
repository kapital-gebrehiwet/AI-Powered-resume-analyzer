@echo off
echo Installing dependencies with pre-built wheels...
echo.

REM Activate venv and use its Python
call venv\Scripts\activate.bat

REM Upgrade pip first
python -m pip install --upgrade pip

REM Install numpy first (has pre-built wheels)
echo Installing numpy...
python -m pip install numpy

REM Install other packages that have wheels
echo Installing FastAPI and server packages...
python -m pip install fastapi==0.104.1 uvicorn[standard]==0.24.0 python-multipart==0.0.6

REM Install NLP packages (these should have wheels)
echo Installing NLP packages...
python -m pip install nltk==3.8.1 PyPDF2==3.0.1 python-docx==1.1.0

REM Install utilities
echo Installing utilities...
python -m pip install pydantic==2.5.0 python-dotenv==1.0.0

REM Try to install spacy (may need Visual Studio Build Tools if this fails)
echo Installing spaCy...
python -m pip install spacy

REM Try to install sentence-transformers
echo Installing sentence-transformers...
python -m pip install sentence-transformers==2.2.2

echo.
echo Done! Now download the spaCy model:
echo python -m spacy download en_core_web_sm
echo.
pause

