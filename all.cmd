@echo off

REM === Activate Conda ===
CALL "%USERPROFILE%\anaconda3\Scripts\activate.bat"

REM === Terminal 1: Backend (FastAPI / main.py) ===
start "Backend" cmd /k "conda activate clp && cd /d C:\Users\Ayan\Desktop\jarvis-ai\backend && python main.py"

timeout /t 1 /nobreak >nul

REM === Terminal 2: Frontend (React / npm start) ===
start "Frontend" cmd /k "cd /d C:\Users\Ayan\Desktop\jarvis-ai\frontend && npm start"
