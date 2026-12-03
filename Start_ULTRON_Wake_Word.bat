@echo off
title ULTRON - Wake Word Service
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Virtual environment not found. Run SETUP.bat first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" wake_service.py
if errorlevel 1 pause
