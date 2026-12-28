@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Ambiente ainda nao instalado. Execute primeiro: instalar.bat
    pause
    exit /b 1
)

echo ============================================================
echo   INICIANDO MEMORIA VIVA (http://127.0.0.1:8000)
echo ============================================================
echo.
echo Mantenha esta janela aberta enquanto usa o sistema.
echo Para encerrar, pressione CTRL+C.
echo.

start "" "http://127.0.0.1:8000"
.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
pause
