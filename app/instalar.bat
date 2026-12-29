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
    python -m venv .venv || goto erro
)

.venv\Scripts\python.exe -m pip install --upgrade pip || goto erro
echo.
echo Instalando dependencias do Memória Viva...
.venv\Scripts\python.exe -m pip install -r requirements.txt || goto erro
where ffmpeg >nul 2>&1 || goto erro
where ffprobe >nul 2>&1 || goto erro

echo.
echo ============================================================
echo   EXECUTANDO DIAGNOSTICO DE HARDWARE
echo ============================================================
.venv\Scripts\python.exe scripts\diagnostico_hardware.py || goto erro

echo.
echo Instalacao concluida!
echo Proximos passos:
echo   1. Se ainda nao tiver o Ollama, instale em: https://ollama.com
echo   2. Para GPU de 24 GB, comece com: ollama pull qwen2.5:14b
echo   3. Para abrir o Memória Viva, execute: iniciar.bat
echo.
pause

exit /b 0
:erro
echo Falha na instalacao. Confira Python, FFmpeg, ffprobe e a mensagem acima.
pause
exit /b 1
