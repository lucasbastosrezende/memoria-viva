@echo off
chcp 65001 >nul
cd /d "%~dp0"

echo ============================================================
echo   MEMORIA VIVA - DOWNLOAD DOS MODELOS PARA GPU 24 GB VRAM
echo ============================================================
echo.

where ollama >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Ollama nao encontrado!
    echo Instale primeiro em: https://ollama.com/download/windows
    pause
    exit /b 1
)

echo [1/4] Baixando qwen2.5:14b (~9.5 GB VRAM - Melhor equilibrio velocidade/qualidade em PT-BR)...
ollama pull qwen2.5:14b || goto erro

echo.
echo [2/4] Baixando qwen2.5:32b (~19.8 GB VRAM - Maxima qualidade de redacao formal em 24 GB)...
ollama pull qwen2.5:32b || goto erro

echo.
echo [3/4] Baixando gemma2:27b (~17.5 GB VRAM - Excelente portugues natural/institucional)...
ollama pull gemma2:27b || goto erro

echo.
echo [4/4] Baixando qwen2.5:7b (~4.9 GB VRAM - Opcao ultra-rapida para comparacao)...
ollama pull qwen2.5:7b || goto erro

echo.
echo ============================================================
echo   TODOS OS MODELOS FORAM BAIXADOS!
echo   Agora voce pode rodar o benchmark comparativo:
echo     .venv\Scripts\python.exe scripts\benchmark_modelos.py
echo ============================================================
pause

exit /b 0
:erro
echo Download interrompido. Verifique o Ollama, a conexao e o espaco livre.
pause
exit /b 1
