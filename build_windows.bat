@echo off
setlocal
echo === Retro95 - Build Windows ===
py -m pip install --upgrade pip
py -m pip install pyinstaller
py -m PyInstaller --noconfirm --clean --windowed --name Retro95 main.py
echo.
echo Build completata. Trovi Retro95.exe in dist\
pause
