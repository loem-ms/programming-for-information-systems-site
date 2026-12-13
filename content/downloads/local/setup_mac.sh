#!/bin/bash
# setup_mac.sh · makes the course's virtual environment (venv) on a Mac, in one go.
# It does the same steps as the page "Your own PC" (LOCAL_SETUP.md), so you can also type them yourself.
# How to use it: put this file and requirements.txt in your course folder, open Terminal in that folder
# and type:   bash setup_mac.sh
# It needs no administrator password and only changes this folder.

# Stop at the first error.
set -e

# 1. Work in the folder that holds this file, and check that requirements.txt is next to it.
cd "$(dirname "$0")"
echo "Course folder: $(pwd)"
if [ ! -f requirements.txt ]; then
    echo "Cannot find requirements.txt in this folder."
    echo "Put requirements.txt in the same folder as setup_mac.sh and run this file again."
    exit 1
fi

# 2. Find a Python that is 3.10 or newer.
PYTHON=""
for name in python3 python3.14 python3.13 python3.12 python3.11 python3.10; do
    if command -v "$name" > /dev/null 2>&1 &&
       "$name" -c "import sys; sys.exit(sys.version_info < (3, 10))" 2> /dev/null; then
        PYTHON="$name"
        break
    fi
done
if [ -z "$PYTHON" ]; then
    echo "No Python 3.10 or newer was found. Install Python from https://www.python.org/downloads/"
    echo "then close Terminal, open it again and run this file again."
    exit 1
fi
echo "Using $("$PYTHON" --version) ($(command -v "$PYTHON"))"

# 3. Make the venv in the folder .venv (only if it is not there yet).
if [ ! -x .venv/bin/python ]; then
    "$PYTHON" -m venv .venv
fi

# 4. Install the course libraries into the venv (this takes a few minutes the first time).
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt

# 5. Check that the libraries can be imported.
.venv/bin/python -c "import gradio, streamlit; print('OK: gradio', gradio.__version__, '· streamlit', streamlit.__version__)"

echo ""
echo "Done. Each time you open a new Terminal for the course, go to this folder and type:"
echo "    source .venv/bin/activate"
