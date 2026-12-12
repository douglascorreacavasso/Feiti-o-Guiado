@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PY=D:\PROGRAMAS\MY_AI\02_MODELOS_MOTORES_E_GERACAO\AutoHipnose\AutoHipnose\.venv\Scripts\python.exe
if not exist "%PY%" (
  echo Nao achei o Python do HIPNO-LAB em %PY%
  pause
  exit /b 1
)
"%PY%" -X utf8 servidor.py
pause
