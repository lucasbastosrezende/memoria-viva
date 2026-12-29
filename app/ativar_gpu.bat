@echo off
cd /d "%~dp0"
echo Opcional para NVIDIA. Requer driver compativel e espaco para bibliotecas CUDA 12.
.venv\Scripts\python.exe -m pip install "nvidia-cublas-cu12>=12,<13" "nvidia-cudnn-cu12>=9,<10" "nvidia-cuda-runtime-cu12>=12,<13" || goto erro
echo Reinicie o aplicativo e confirme cuda no teste de voz.
pause
exit /b 0
:erro
echo Falha ao instalar bibliotecas. Confira o driver e a instalacao do aplicativo.
pause
exit /b 1
