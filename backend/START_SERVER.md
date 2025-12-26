# 🚀 How to Start the Backend Server

## Important: Run from the `backend` directory!

The server must be started from the `backend` folder, not the root project folder.

## Steps:

1. **Open a terminal/PowerShell**

2. **Navigate to the backend directory:**
   ```bash
   cd "D:\software projects\AI powered smart resume analyzer\backend"
   ```

3. **Activate virtual environment:**
   ```bash
   # Option 1: If PowerShell execution policy allows:
   .\venv\Scripts\Activate.ps1
   
   # Option 2: Use Python directly (no activation needed):
   # Just use: .\venv\Scripts\python.exe instead of python
   ```

4. **Start the server:**
   ```bash
   # If venv is activated:
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   
   # Or without activation:
   .\venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

5. **You should see:**
   ```
   INFO:     Uvicorn running on http://0.0.0.0:8000
   INFO:     Application startup complete.
   ✅ Backend ready!
   ```

6. **Test it:**
   - Open browser: http://localhost:8000/health
   - Should see: `{"status": "healthy"}`
   - API docs: http://localhost:8000/docs

## Common Issues:

**"No module named 'app'"**
- You're in the wrong directory! Make sure you're in the `backend` folder.

**Port already in use:**
- Change port: `--port 8001`
- Or kill the process using port 8000

**Import errors:**
- Make sure all dependencies are installed
- Check virtual environment is activated

