@echo off
title ULTRON - Setup
cd /d "%~dp0"
where py >nul 2>nul
if %ERRORLEVEL% EQU 0 (
  py -3.11 ULTRON_SETUP.py
) else (
  python ULTRON_SETUP.py
)
if errorlevel 1 pause
