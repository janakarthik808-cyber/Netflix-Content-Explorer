@echo off
title Netflix Content Explorer - Pro Edition
cd /d "%~dp0"
echo.
echo ============================================================
echo        NETFLIX CONTENT EXPLORER  --  PRO EDITION
echo ============================================================
echo  1. Core Application (Required 1-11 Menu)
echo  2. Pro Analytics Suite (15 Advanced Modules + Charts + HTML)
echo  3. Generate Full Pro Demo (Charts + HTML Dashboard + Exports)
echo  4. Open HTML Dashboard Report
echo  5. Exit
echo ============================================================
set /p choice=Select an option (1-5):

if "%choice%"=="1" python netflix_explorer.py
if "%choice%"=="2" python advanced_suite.py
if "%choice%"=="3" python advanced_suite.py --all
if "%choice%"=="4" start "" "reports\Netflix_Pro_Dashboard.html"
if "%choice%"=="5" exit /b
echo.
pause
