@echo off
title Reaction Kinetics Explorer Launcher
echo ======================================================
echo   Starting Reaction Kinetics Explorer Web Application
echo ======================================================
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe run_kinetics.py
) else if exist "..\.venv\Scripts\python.exe" (
    ..\.venv\Scripts\python.exe run_kinetics.py
) else (
    python run_kinetics.py
)
pause
