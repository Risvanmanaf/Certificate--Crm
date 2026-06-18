@echo off
setlocal
cd /d "%~dp0"

where python >nul 2>nul
if %errorlevel%==0 (
  python "%~dp0run_crm.py"
) else (
  where py >nul 2>nul
  if %errorlevel%==0 (
    py -3 "%~dp0run_crm.py"
  ) else (
    echo Python was not found. Install Python 3, then run this file again.
    exit /b 1
  )
)
