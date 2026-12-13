@echo off
chcp 65001 >nul
title Feitiço Guiado
cd /d "%~dp0PROGRAMA"
call "INICIAR.bat" %*
