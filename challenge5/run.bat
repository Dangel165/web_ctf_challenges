@echo off
chcp 65001 >nul
title Starting Challenge 5

echo ========================================
echo  Starting Challenge 5
echo  Server: http://localhost:5005
echo ========================================
echo.

set PYTHON=

where python >nul 2>&1
if %errorlevel% == 0 (
    set PYTHON=python
    goto :found
)

where python3 >nul 2>&1
if %errorlevel% == 0 (
    set PYTHON=python3
    goto :found
)

for %%p in (
    "%LOCALAPPDATA%\Programs\Python\Python313\python.exe"
    "%LOCALAPPDATA%\Programs\Python\Python312\python.exe"
    "%LOCALAPPDATA%\Programs\Python\Python311\python.exe"
    "%LOCALAPPDATA%\Programs\Python\Python310\python.exe"
    "%LOCALAPPDATA%\Programs\Python\Python39\python.exe"
    "C:\Python313\python.exe"
    "C:\Python312\python.exe"
    "C:\Python311\python.exe"
    "C:\Python310\python.exe"
    "C:\Python39\python.exe"
) do (
    if exist %%p (
        set PYTHON=%%p
        goto :found
    )
)

echo [ERROR] Python not found. Please install Python from https://www.python.org
pause
exit /b 1

:found
echo [OK] Python found: %PYTHON%
echo.
echo [INFO] Installing required libraries...
%PYTHON% -m pip install flask requests --quiet
echo [OK] Libraries installed.
echo.
echo [INFO] Starting server at http://localhost:5005
echo [INFO] Press Ctrl+C to stop the server.
echo.
%PYTHON% app.py
pause
