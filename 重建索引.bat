@echo off
setlocal
cd /d "%~dp0"

set "PY=D:\Interpreter\Python3.12.7\python.exe"
if not exist "%PY%" set "PY=C:\Users\xin shen\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe"

echo [1/1] Rebuilding index...
"%PY%" _build_index.py

echo.
echo Done. Press any key to close this window.
pause >nul
endlocal
