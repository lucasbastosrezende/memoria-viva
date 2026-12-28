@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ============================================================
echo   MEMORIA VIVA - INSTALACAO DO AMBIENTE PYTHON
echo ============================================================
echo.

where python >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python 3.11+ nao encontrado no PATH.
    echo Instale o Python em https://www.python.org/downloads/ marcando "Add Python to PATH".
    pause
    exit /b 1
)

if not exist ".venv" (
    echo Criando ambiente virtual (.venv)...
    python -m venv .venv
)

call .venv\Scripts\activate.bat
python -m pip install --upgrade pip
echo.
echo Instalando dependencias do Memória Viva...
pip install -r requirements.txt

echo.
echo ============================================================
echo   EXECUTANDO DIAGNOSTICO DE HARDWARE
echo ============================================================
python scripts\diagnostico_hardware.py

echo.
echo Instalacao concluida!
echo Proximos passos:
echo   1. Se ainda nao tiver o Ollama, instale em: https://ollama.com
echo   2. Para GPU de 24 GB, execute: baixar_modelos_24gb.bat
echo   3. Para abrir o Memória Viva, execute: iniciar.bat
echo.
pause
