@echo off
set "PYTHON_PATH=%~dp0python\python.exe"
if not exist "%PYTHON_PATH%" (
    echo [ERROR] Can't find python.exe at %PYTHON_PATH%
    pause
    exit /b
)
echo [1/3] Installing ultralytics for YOLO nodes...
"%PYTHON_PATH%" -m pip install ultralytics -i https://pypi.tuna.tsinghua.edu.cn/simple
echo [2/3] Installing ffmpeg & math libraries for Video/Math nodes...
"%PYTHON_PATH%" -m pip install imageio-ffmpeg numexpr -i https://pypi.tuna.tsinghua.edu.cn/simple
echo [3/3] Checking comfyui-manager...
if exist "%~dp0ComfyUI\custom_nodes\ComfyUI-Manager" (
    echo [INFO] ComfyUI-Manager already exists.
) else (
    echo [INFO] Cloning ComfyUI-Manager...
    "%~dp0git\cmd\git.exe" clone https://github.com/ltdrdata/ComfyUI-Manager.git "%~dp0ComfyUI\custom_nodes\ComfyUI-Manager"
)
echo [DONE] All dependencies fixed. Please RESTART ComfyUI.
pause
