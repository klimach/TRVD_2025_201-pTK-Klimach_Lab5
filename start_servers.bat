@echo off
chcp 65001 >nul
echo ==========================================
echo    Friendline - Run servers
echo ==========================================
echo.

echo [1/2] Run FastAPI backend...
start "FastAPI Backend" cmd /k "venv\Scripts\activate && uvicorn main:app --reload"

timeout /t 3 /nobreak >nul

echo [2/2] Run Vue.js dev server...
start "Vue.js SPA" cmd /k "cd spa && npm run dev"

echo.
echo ==========================================
echo   Servers started!
echo ==========================================
echo.
echo FastAPI:  http://localhost:8000
echo Vue SPA:  http://localhost:5173
echo API Docs: http://localhost:8000/docs
echo.
echo Press any to exit...
pause >nul
