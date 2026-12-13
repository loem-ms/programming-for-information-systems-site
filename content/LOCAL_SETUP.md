# Your own PC · Virtual environment setup

**Class route.** Start in Week 7 with a Gradio board in Colab. In Week 8, download the ZIP, extract it and open a terminal in the folder containing `my_app/`. Run `python my_app/screen.py`. Close with Ctrl+C before changing screens. The text menu is optional. Use only fictional data.

You can take the whole course in **Google Colab** (the default, in your browser, with nothing to install) or **on your own PC**. This page walks you through setting up your own PC step by step, using a small **virtual environment (`venv`)** that needs no administrator rights.

You do not have to decide once for the whole semester. You can start in Colab and move your folder to your PC later, or move it back.

## Colab or your own PC?

| | **Google Colab (default)** | **Your own PC** |
|---|---|---|
| **Install needed** | Nothing — only a web browser and a Google account | Python 3.10+ and one course folder (about 10 minutes once) |
| **Internet** | Needed while you work | Needed once to install; after that, everything runs offline |
| **Where your files live** | Google Drive (`MyDrive/my_foodbridge` or `MyDrive/my_app`) | A folder on your laptop (for example `Documents/foodbridge_course`) |
| **Weeks 7–8 mini app (`my_app/`)** | Runs inside the notebook, including the Gradio screen | Runs in notebooks **and** directly from a terminal (`tests.py`, `menu.py`, `screen.py`) |
| **Final project · Track B screens** | **Gradio** | **Gradio**, **Streamlit**, or **tkinter** |
| **Best when …** | You want zero setup, or you use a shared computer | Your internet drops often, you want to work in VS Code, or you choose Streamlit / tkinter for Track B |

If you choose Colab, go back to [Setup · Option A](SETUP.md). If you choose your own PC, follow Steps 1–5 below once.

## Why use a virtual environment (`venv`)?

On a computer, different projects can need different Python libraries. Installing libraries into the whole computer can cause conflicts or ask for administrator rights.

A **virtual environment** (short: **venv**) is simply a private folder called `.venv` inside your course folder. It holds a clean copy of Python and the libraries for **this course only**, without touching anything else on your PC.

---

## Set up your PC once (Steps 1–5)

Do the manual steps below if you can: typing five short commands shows you what is happening, and makes any error easy to fix. (If you prefer a one-click shortcut after installing Python, jump to **Optional shortcut · One-click setup scripts** below.)

### Step 1 · Install Python 3.10 or newer

1. Go to [python.org/downloads](https://www.python.org/downloads/) and download the latest **Python 3** (any version **3.10 or newer**, such as 3.12 or 3.13).
2. Run the installer:
   - **Windows:** on the **first screen** of the installer, tick **"Add python.exe to PATH"** at the bottom, then click **Install Now**. (This does not need administrator rights.)
   - **macOS:** open the downloaded `.pkg` file and click through the standard steps.
3. Open a **new** terminal window so it sees the new Python:
   - **Windows:** press the **Windows** key, type `PowerShell`, and press **Enter**.
   - **macOS:** press **Cmd + Space**, type `Terminal`, and press **Enter**.
4. Check your Python version:
   - **Windows:**
     ```text
     py --version
     ```
   - **macOS / Linux:**
     ```text
     python3 --version
     ```
   You should see `Python 3.10...` or higher (for example `Python 3.12.8` or `Python 3.13.2`). If you see `3.9` or "not found", check **When something goes wrong** at the bottom of this page.

### Step 2 · Make one course folder

Keep all your course files in one plain folder, such as `Documents/foodbridge_course`.

1. Create a folder named `foodbridge_course` inside your `Documents` folder.
2. Right-click [`requirements.txt`](/downloads/local/requirements.txt) → **Save link as…**, and save it inside `foodbridge_course` (make sure the file is named `requirements.txt`, not `requirements.txt.txt`).
3. Move your terminal into that folder:
   - **Windows (PowerShell or `cmd`):**
     ```text
     cd "$HOME\Documents\foodbridge_course"
     ```
     *(Tip: in Windows File Explorer, you can also open the folder, right-click an empty space, and click **Open in Terminal**.)*
   - **macOS / Linux:**
     ```text
     cd ~/Documents/foodbridge_course
     ```
     *(Tip: in macOS Finder, you can also right-click the folder and click **New Terminal at Folder**.)*

### Step 3 · Create the virtual environment (`.venv`)

Inside your `foodbridge_course` folder, run:

- **Windows:**
  ```text
  py -m venv .venv
  ```
- **macOS / Linux:**
  ```text
  python3 -m venv .venv
  ```

Wait a few seconds until the prompt comes back. Python has created a folder named `.venv` inside your course folder. (On macOS and Linux, folders that start with a dot `.` are hidden in Finder; that is normal.)

### Step 4 · Activate the virtual environment

Activating tells your current terminal window to use the Python inside `.venv`. Run the command for your terminal:

- **Windows (PowerShell):**
  ```text
  .venv\Scripts\Activate.ps1
  ```
- **Windows (Command Prompt / `cmd`):**
  ```text
  .venv\Scripts\activate.bat
  ```
- **macOS / Linux:**
  ```text
  source .venv/bin/activate
  ```

Look at the start of your terminal line. You should now see **`(.venv)`** on the left:

```text
(.venv) PS C:\Users\you\Documents\foodbridge_course>
```

**Did Windows PowerShell print a red "running scripts is disabled on this system" message?**
Windows blocks `.ps1` scripts on a fresh laptop until you allow local scripts for your user account. Run this command **once** in PowerShell (no administrator rights needed):

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

If PowerShell asks to confirm, type `Y` and press **Enter**. Then run `.venv\Scripts\Activate.ps1` again.

### Step 5 · Install the course libraries and check them

Make sure **`(.venv)`** is showing at the start of your terminal line. (Once `.venv` is active, the command is `python` and `pip` on **both** Windows and macOS.)

1. Install the course libraries from `requirements.txt`:
   ```text
   pip install -r requirements.txt
   ```
   This installs **Gradio**, **Streamlit**, **Jupyter Notebook**, and **Matplotlib**. The first time takes two to five minutes depending on your internet speed.
2. Check that Python can load the libraries:
   ```text
   python -c "import gradio, streamlit"
   ```
   If nothing red appears and the prompt returns cleanly, your setup is ready!

---

## Optional shortcut · One-click setup scripts

After you finish **Step 1** (installing Python 3.10+ from python.org), these short scripts do Steps 3 and 5 for you automatically. They need **no administrator rights** and only touch your course folder. You can open either file in Notepad or TextEdit to read every commented line.

1. Put [`requirements.txt`](/downloads/local/requirements.txt) in your course folder.
2. Download the script for your computer into the **same** folder:
   - **Windows:** save [`setup_windows.bat`](/downloads/local/setup_windows.bat) next to `requirements.txt`, then double-click `setup_windows.bat`.
   - **macOS:** save [`setup_mac.sh`](/downloads/local/setup_mac.sh) next to `requirements.txt`, open Terminal in that folder, and run:
     ```text
     bash setup_mac.sh
     ```
3. When the script says `Done`, activate `.venv` whenever you open a terminal to work (Step 4 above).

---

## Open the weekly notebooks on your PC

On the [course home](README.md), click **.ipynb** in the **Download** column and save the week's notebook into your course folder (`foodbridge_course`). You have two good ways to open it:

### Option 1 · VS Code (popular for editing `.py` files too)

1. Install [Visual Studio Code](https://code.visualstudio.com/) and open it.
2. Click the **Extensions** icon on the left bar and install **Python** and **Jupyter** (both by Microsoft).
3. Click **File → Open Folder…** and open your `foodbridge_course` folder.
4. Click the week's `.ipynb` file to open it.
5. Click **Select Kernel** at the top right of the notebook → **Python Environments** → choose **`.venv`**.

### Option 2 · Jupyter Notebook in your web browser

1. Open a terminal in your `foodbridge_course` folder and activate `.venv` (`(.venv)` must show).
2. Run:
   ```text
   jupyter notebook
   ```
3. Your web browser opens a local page listing the files in your course folder. Click the week's `.ipynb` file.
4. When you finish working, save your notebook, go back to the terminal, and press **Ctrl + C** (then `y`) to stop Jupyter.

### How the setup cell works on your PC

Run the first cell of every notebook (**▶ Run this cell first (setup)**), just as in Colab. On your PC it skips Google Drive, unpacks `foodbridge_kit/`, and keeps your project folder (`my_foodbridge/` in Weeks 4–6 and Track A; `my_app/` in Weeks 7–8 and Track B) **right next to the notebook** inside your course folder.

---

## Run the mini app (`my_app/`) from the terminal

In Weeks 7–8 (and Final project **Track B**), you build your own app inside `my_app/`.

**Important rule:** always run commands from **your course folder — the folder that holds `my_app/`** (never from *inside* `my_app/`), with **`(.venv)`** active:

```text
foodbridge_course/          <-- run your commands here, with (.venv) active
  .venv/
  requirements.txt
  Week_08.ipynb
  my_app/
    logic.py
    tests.py
    menu.py
    screen.py
    screen_streamlit.py     (optional, Track B)
    screen_tk.py            (optional, Track B)
    offers.json
```

With `(.venv)` active in `foodbridge_course`:

- **Run your unit tests:**
  ```text
  python my_app/tests.py
  ```
- **Run the text menu:**
  ```text
  python my_app/menu.py
  ```
  Type `1`, `2`, `3`, `4`, or `q` to quit.
- **Run the Gradio browser screen** (Week 8 and Track B default):
  ```text
  python my_app/screen.py
  ```
  Gradio prints a local address such as `http://127.0.0.1:7860`. Open that address in your browser. Press **Ctrl + C** in the terminal when you want to stop the server.
- **Run a Streamlit browser screen** (Track B option on your own PC):
  ```text
  streamlit run my_app/screen_streamlit.py
  ```
  Your browser opens `http://localhost:8501` (if Streamlit asks for an email on the first run, press **Enter** to leave it blank). Press **Ctrl + C** in the terminal to stop it.
- **Run a tkinter desktop window** (Track B option on your own PC; built into Python):
  ```text
  python my_app/screen_tk.py
  ```
  A desktop window opens; close the window to stop the program.

*(If you choose Final project **Track A** instead, your folder is `my_foodbridge/`; see [Setup](SETUP.md) for running `app.py`.)*

---

## Moving `my_app/` between Google Drive and your PC

Because `my_app/` is just a plain folder of `.py` and `.json` files, you can move it either way:

- **From Colab (Google Drive) to your PC:**
  1. In Colab, the Weeks 7–8 setup cell saves your files in Google Drive under `MyDrive/my_app`.
  2. Open [Google Drive](https://drive.google.com/) in your browser, right-click the **`my_app`** folder, and click **Download**.
  3. Unzip the downloaded `.zip` file and put the `my_app` folder inside your `foodbridge_course` folder.
  4. Check that `logic.py` sits directly inside `foodbridge_course/my_app/logic.py` (not nested twice as `my_app/my_app/logic.py`).
- **From your PC back to Colab (Google Drive):**
  1. Open [Google Drive](https://drive.google.com/) (`MyDrive`).
  2. If `MyDrive/my_app` does not exist yet, drag your `my_app` folder from your PC into `MyDrive`. If it already exists, open `MyDrive/my_app` and upload your updated `.py` and `.json` files into it (choose **Replace existing files**).
  3. Open your notebook in Colab and run the setup cell.

---

## Leaving and coming back next time

- **When you finish for the day:** stop any running server with **Ctrl + C**, then leave the virtual environment by typing:
  ```text
  deactivate
  ```
  `(.venv)` disappears from the prompt (closing the terminal window also leaves `.venv`).
- **Next time you work on the course:** you do **not** run `venv` or `pip install` again — `.venv` and all your libraries are already saved in your course folder. Simply open a terminal in `foodbridge_course` and activate `.venv` again:
  - **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`
  - **Windows (`cmd`):** `.venv\Scripts\activate.bat`
  - **macOS / Linux:** `source .venv/bin/activate`

---

## When something goes wrong

| What you see | Why it happens and how to fix it |
|---|---|
| `'python'` or `'py' is not recognized` / `command not found` | **Windows:** Python is not installed or **"Add python.exe to PATH"** was not ticked. Run the python.org installer again (choose **Modify** → **Next** → tick **Add Python to environment variables**), then open a **new** terminal. Also try `py --version`. **macOS:** before activating `.venv`, type `python3`, not `python`; after installing from python.org, close Terminal and open a new window. |
| `Python 3.9...` or an older version appears | macOS includes an older system Python 3.9, or an older Python is first on your PATH. Install Python 3.10+ from [python.org/downloads](https://www.python.org/downloads/), **close and reopen** your terminal, and check `python3 --version` (or try `python3.12 -m venv .venv` on macOS, `py -3.12 -m venv .venv` on Windows). If you already made `.venv` with 3.9, delete the `.venv` folder and create it again. |
| PowerShell says `running scripts is disabled on this system` | Windows PowerShell blocks `.ps1` files by default. Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, type `Y`, and run `.venv\Scripts\Activate.ps1` again — or open **Command Prompt (`cmd`)** instead and run `.venv\Scripts\activate.bat`. |
| `pip install` worked, but `ModuleNotFoundError: No module named 'gradio'` (or `'streamlit'`) | `pip` installed outside `.venv` because `.venv` was not active, or your notebook is using a different Python kernel. Check that **`(.venv)`** appears at the start of your terminal line, then run `pip install -r requirements.txt`. In VS Code, click the kernel name at the top right and select **`.venv`**. |
| `ImportError: cannot import name 'HfFolder' from 'huggingface_hub'` | Gradio was installed on **Python 3.9** without a version cap on `huggingface_hub`. **Best fix:** install Python 3.10+ from python.org, delete `.venv`, and create `.venv` again. **Quick fix on Python 3.9** (with `(.venv)` active): run `pip install "huggingface_hub<1.0"`. |
| `Cannot find empty port` or `Address already in use` | An earlier Gradio, Streamlit, or Jupyter server is still running in another terminal window or notebook cell. Find that terminal and press **Ctrl + C** (or close that terminal window), then run your command again. |
| Windows Defender Firewall or macOS firewall pops up when starting Gradio, Streamlit, or Jupyter | Your app only needs to talk to the browser on **your own laptop** (`127.0.0.1` / `localhost`). If you do not have administrator rights, click **Cancel** — the local address in your browser will still work. On your own PC, if you click **Allow**, tick **Private networks** only (never Public networks on café or campus Wi-Fi). |
| `ModuleNotFoundError: No module named 'tkinter'` (or `'_tkinter'`) | Some Linux systems (and Homebrew Python on macOS) package `tkinter` separately. **Ubuntu / Debian Linux:** `sudo apt install python3-tk`. **Fedora:** `sudo dnf install python3-tkinter`. **macOS:** install Python from [python.org/downloads](https://www.python.org/downloads/) (which includes `tkinter`), or run `brew install python-tk` if you used Homebrew. |
| `can't open file '.../my_app/tests.py'` or `my_app/offers.json` is not found | Your terminal is in the wrong folder (for example inside `my_app/` itself, or in your home folder). Use `cd` to move into your course folder — the folder that **holds** `my_app/` — and run `python my_app/tests.py` from there. |

Still stuck? See [questions and help](CONTRIBUTING.md).
