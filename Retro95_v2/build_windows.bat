@echo off
setlocal
cd /d "%~dp0"
echo === Preparazione strumenti ===
py -m pip install --upgrade pip
py -m pip install pyinstaller
py -m PyInstaller --noconfirm --clean --onefile --windowed --name Retro95 main.py
if errorlevel 1 (
  echo Errore durante la compilazione.
  pause
  exit /b 1
)
where ISCC >nul 2>nul
if errorlevel 1 (
  echo.
  echo Inno Setup 6 non e' installato o ISCC non e' nel PATH.
  echo Installa Inno Setup 6 da https://jrsoftware.org/isinfo.php
  echo Poi apri installer\Retro95.iss con Inno Setup Compiler.
  pause
  exit /b 0
)
ISCC installer\Retro95.iss
if errorlevel 1 (
  echo Errore nella creazione dell'installer.
  pause
  exit /b 1
)
echo.
echo Completato: dist\Retro95-Setup.exe
pause
