@echo off
set "PY=%TEMP%\py312b\Scripts\python.exe"
if not exist "%PY%" set "PY=python"
"%PY%" "%~dp0scripts\props\kalshi-props-capture.py" %*
