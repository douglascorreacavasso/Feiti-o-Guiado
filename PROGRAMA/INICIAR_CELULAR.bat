@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PY=D:\PROGRAMAS\MY_AI\02_MODELOS_MOTORES_E_GERACAO\AutoHipnose\AutoHipnose\.venv\Scripts\python.exe
if not exist "%PY%" (
  echo Nao achei o Python do HIPNO-LAB em %PY%
  pause
  exit /b 1
)
echo Feitico Guiado - janela no computador + CELULAR pelo navegador (so a rede de casa), pela peca comum _COMUM\CELULAR.
echo O endereco e o PIN de 6 numeros aparecem abaixo e no botao 'Celular' da janela. O PIN e NOVO toda vez que abrir.
echo O Windows pode perguntar do Firewall: permita so em Rede privada.
"%PY%" -X utf8 feitico_v2\janela_v2.py --celular
pause
