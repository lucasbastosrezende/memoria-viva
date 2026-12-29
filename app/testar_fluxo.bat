@echo off
chcp 65001 >nul
cd /d "%~dp0"
set PYTHONUTF8=1
.venv\Scripts\python.exe scripts\test_api_e2e.py || goto erro
.venv\Scripts\python.exe scripts\testar_voz.py --whisper tiny auto --llm qwen2.5:14b || goto erro
echo Ensaio concluido. Confira se a transcricao e a minuta correspondem a fala.
pause
exit /b 0
:erro
echo Ensaio incompleto. Confira o erro acima e o README.
pause
exit /b 1
