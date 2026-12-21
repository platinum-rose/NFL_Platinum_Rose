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
if not "%BKR%"=="0" exit /b 1
if not "%DKP%"=="0" exit /b 1
exit /b 0
