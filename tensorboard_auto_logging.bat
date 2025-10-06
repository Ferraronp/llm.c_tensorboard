@echo off
setlocal
echo Waiting start Docker...

:wait_docker
docker info >nul 2>&1
if errorlevel 1 (
    timeout /t 5 >nul
    goto wait_docker
)

echo Docker started. Start TensorBoard and container...

if not exist venv (
    echo [INFO] Creating virtual environment...
    python -m venv venv
    py -m ensurepip --upgrade >nul
    pip install --upgrade pip >nul
    pip install tensorboardX tensorboard >nul
)

call venv\Scripts\activate

echo [INFO] Starting TensorBoard on http://localhost:6006
start "TensorBoard" tensorboard --logdir runs --port 6006

echo [INFO] Starting live logger...
start "TensorBoard Live Logger" python log_to_tensorboard.py

echo [INFO] Starting container...
docker run --gpus all -it --rm ^
    -v "%cd%\llm-data:/workspace/llm.c/dev/data" ^
    -v "%cd%\llm-checkpoints:/workspace/llm.c/checkpoints" ^
    llm-c

echo [INFO] Training finished. You can close TensorBoard and logger windows manually.
pause