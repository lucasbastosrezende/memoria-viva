@echo off
chcp 65001 >nul
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Ambiente ainda nao instalado. Execute primeiro: instalar.bat
    pause
    exit /b 1
)

echo ============================================================
echo   MEMORIA VIVA - BENCHMARK COMPARATIVO DE MODELOS LOCAIS
echo ============================================================
echo.
.venv\Scripts\python.exe scripts\benchmark_modelos.py

echo.
echo Se o relatorio foi gerado, ele esta em: data\benchmark_relatorio.md
pause
