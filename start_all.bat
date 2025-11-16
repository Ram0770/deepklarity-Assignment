@echo off
REM This script runs both backend and frontend
REM Backend on port 8001, Frontend on port 5173

echo ========================================
echo AI Wiki Quiz Generator
echo ========================================
echo.
echo Starting backend on port 8001...
start cmd /k "cd /d c:\Users\HP\Desktop\DeepClarity Assignment\ai-quiz-generator\backend && C:/Users/HP/Desktop/DeepClarity Assignment/ai-quiz-generator/backend/venv/Scripts/python.exe -m uvicorn main:app --port 8001"

echo.
echo Waiting 5 seconds for backend to start...
timeout /t 5

echo.
echo Starting frontend on port 5173...
start cmd /k "cd /d c:\Users\HP\Desktop\DeepClarity Assignment\ai-quiz-generator\frontend && npm install && npm run dev"

echo.
echo ========================================
echo Backend: http://localhost:8001
echo Frontend: http://localhost:5173
echo ========================================
echo.
pause
