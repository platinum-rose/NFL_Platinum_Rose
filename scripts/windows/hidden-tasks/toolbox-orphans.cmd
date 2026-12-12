@echo off
cd /d E:\dev\projects\NFL_Dashboard
echo ==== %DATE% %TIME% toolbox --cadence orphans ==== >> "E:\dev\projects\NFL_Dashboard\logs\toolbox-orphans.log"
"C:\Program Files\nodejs\node.exe" scripts\toolbox.mjs --cadence orphans >> "E:\dev\projects\NFL_Dashboard\logs\toolbox-orphans.log" 2>&1
set RC=%ERRORLEVEL%
echo ==== exit %RC% ==== >> "E:\dev\projects\NFL_Dashboard\logs\toolbox-orphans.log"
exit /b %RC%
