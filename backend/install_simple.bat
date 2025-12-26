@echo off
echo Installing dependencies step by step...
echo.

REM Make sure we're using the venv Python
set PYTHON=venv\Scripts\python.exe

echo Step 1: Installing core packages...
%PYTHON% -m pip install --upgrade pip
%PYTHON% -m pip install fastapi uvicorn[standard] python-multipart

echo.
echo Step 2: Installing NLP packages...
%PYTHON% -m pip install nltk PyPDF2 python-docx

echo.
echo Step 3: Installing utilities (trying latest versions with wheels)...
%PYTHON% -m pip install "pydantic>=2.5.0" python-dotenv

echo.
echo Step 4: Installing AI packages (this may take a while)...
%PYTHON% -m pip install sentence-transformers

echo.
echo Step 5: Downloading NLTK data...
%PYTHON% -c "import nltk; nltk.download('punkt'); nltk.download('stopwords'); nltk.download('averaged_perceptron_tagger')"

echo.
echo Done! Now you can start the server.
pause

