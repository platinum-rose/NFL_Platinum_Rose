@echo off
rem Public game lines, no login: Bookmaker board, then DraftKings Predictions. One failing does not stop the other.
cd /d E:\dev\projects\NFL_Dashboard
set "LOG=logs\public-lines.log"
echo ==== %date% %time% public-lines ====>> "%LOG%"
"C:\Program Files\nodejs\node.exe" scripts\props\bkr-public-lines.mjs --league nfl >> "%LOG%" 2>&1
set "BKR=%errorlevel%"
"C:\Program Files\nodejs\node.exe" scripts\props\dkp-public-lines.mjs >> "%LOG%" 2>&1
set "DKP=%errorlevel%"
echo ==== exit bkr=%BKR% dkp=%DKP% ====>> "%LOG%"
rem 2026-12-23: lines.bookmaker.eu redirects to the bookmaker.eu home page (since 12/22), so the BKR poll
rem always fails; it is still run (and logged) but no longer fails the task. The signed-in NFL_Bookmaker_SGP_Sync
rem capture covers BKR lines. Restore the line below once the public page returns.
rem if not "%BKR%"=="0" exit /b 1
if not "%DKP%"=="0" exit /b 1
exit /b 0
