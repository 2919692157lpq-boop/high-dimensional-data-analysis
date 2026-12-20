@echo off
setlocal
cd /d "%~dp0.."
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
set "PATH=%CD%\.venv\Scripts;%PATH%"
set "PYTHONPATH="
set "MPLCONFIGDIR=%CD%\references\local\.cache-mpl"
set "JUPYTER_CONFIG_DIR=%CD%\references\local\.jupyter-config"
set "JUPYTER_DATA_DIR=%CD%\references\local\.jupyter-data"
set "JUPYTER_RUNTIME_DIR=%CD%\references\local\.jupyter-runtime"
set "IPYTHONDIR=%CD%\references\local\.ipython"
if not exist ".venv\Scripts\python.exe" goto missing
if not exist "references\local\A06\lab.ipynb" goto missing
cd /d "%CD%\references\local\A06"
"..\..\..\.venv\Scripts\python.exe" -m jupyterlab --ServerApp.ip=127.0.0.1 --ServerApp.root_dir="%CD%" --LabApp.default_url="/lab/tree/lab.ipynb" --ServerApp.default_url="/lab/tree/lab.ipynb" %*
if errorlevel 1 if "%~1"=="" pause
exit /b
:missing
echo Please see course\README.md for local setup.
pause
