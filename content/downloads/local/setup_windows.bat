@echo off
rem setup_windows.bat - makes the course's virtual environment (venv) on Windows, in one go.
rem It does the same steps as the page "Your own PC" (LOCAL_SETUP.md), so you can also type them yourself.
rem How to use it: put this file and requirements.txt in your course folder, then double-click this file.
rem It needs no administrator rights and only changes this folder.

rem 1. Work in the folder that holds this file, and check that requirements.txt is next to it.
cd /d "%~dp0"
echo Course folder: %CD%
if not exist requirements.txt (
    echo Cannot find requirements.txt in this folder.
    echo Put requirements.txt in the same folder as setup_windows.bat and run this file again.
    pause
    exit /b 1
)

rem 2. Check that Python 3.10 or newer is installed (py is the Python launcher from python.org).
py -c "import sys; sys.exit(sys.version_info < (3, 10))" 2>nul
if errorlevel 1 (
    echo No Python 3.10 or newer was found. Install Python from https://www.python.org/downloads/
    echo Tick "Add python.exe to PATH" in the installer, then run this file again.
    pause
    exit /b 1
)
py --version

rem 3. Make the venv in the folder .venv (only if it is not there yet).
if not exist .venv\Scripts\python.exe (
    py -m venv .venv
    if errorlevel 1 (
        echo Could not create the virtual environment .venv.
        pause
        exit /b 1
    )
)

rem 4. Install the course libraries into the venv (this takes a few minutes the first time).
.venv\Scripts\python -m pip install --upgrade pip
.venv\Scripts\python -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo Installing the libraries failed. Check your internet connection, or read
    echo "When something goes wrong" on the page Your own PC.
    pause
    exit /b 1
)

rem 5. Check that the libraries can be imported.
.venv\Scripts\python -c "import gradio, streamlit; print('OK: gradio', gradio.__version__, '- streamlit', streamlit.__version__)"
if errorlevel 1 (
    echo.
    echo Library check failed. Read "When something goes wrong" on the page Your own PC.
    pause
    exit /b 1
)

echo.
echo Done. Each time you open a new terminal for the course, go to this folder and type:
echo     .venv\Scripts\activate
pause
