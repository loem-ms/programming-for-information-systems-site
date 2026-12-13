# Setup

Read this page before you open your first notebook, and come back to it whenever a notebook will not run.

## Where will you work? Colab (default) or your own PC

You can complete the course in your web browser with **Google Colab** or offline on **your own PC**:

- **Google Colab (default, Option A below):** you need only a web browser and a Google account. Every notebook carries its own copy of the course system, so there is **nothing to install and no files to upload**. Works for every week, the Weeks 7–8 `my_app/` mini app (including Gradio), and both tracks of the Final project.
- **Your own PC ([step-by-step virtual environment guide](LOCAL_SETUP.md)):** you install Python 3.10 or newer once and create a small virtual environment (`venv`) in one course folder, with no administrator rights. Choose this if you prefer working offline, want to run `.py` files in VS Code or a terminal, or want to build Final project **Track B** with **Streamlit** or **tkinter** (as well as Gradio).

You can switch later: [Your own PC](LOCAL_SETUP.md) shows how to move your folder between Google Drive and your laptop.

## Option A · Google Colab (default)

1. On the [course home](README.md), click **Open in Colab** for your week.
2. **File → Save a copy in Drive.** Do this first, every week. Changes you make before saving a copy can be lost.
3. Work in your copy (its name starts with "Copy of").
4. Run the first code cell, **▶ Run this cell first (setup)**. It prints `✅ FoodBridge system ready`.
5. Work from top to bottom. Use **Shift + Enter** to run a cell.

**Things to know about Colab**

- If Colab says the runtime was reset or disconnected, run the setup cell again, then the cells you need.
- When confused, use **Runtime → Restart session and run all**. This runs everything fresh, in order.
- **From Week 4 onward**, the setup cell offers to connect Google Drive so your `my_foodbridge/` folder (or `my_app/` in Weeks 7–8) is saved in `MyDrive/` and stays with you from week to week. If you decline Drive access, Colab keeps the folder in a temporary location for the current session only — it **disappears when the runtime disconnects** (download a copy or reconnect Drive if you want to keep your files). Your notebook itself is always safe in Drive once you save a copy.
- Colab currently uses Python 3.13 (checked in November 2026). The course works with any Python from 3.9 on, so a newer Colab version is fine.

## Option B · Your own PC

If you prefer working offline or running your files from a terminal or VS Code, follow **[Your own PC · Virtual environment setup](LOCAL_SETUP.md)**. In summary:

1. Install **Python 3.10 or newer** from [python.org](https://www.python.org/downloads/) (on Windows, tick **"Add python.exe to PATH"**).
2. Create one course folder, create and activate a virtual environment (`.venv`), and install [`requirements.txt`](/downloads/local/requirements.txt) (or run the optional one-click setup script on that page).
3. On the [course home](README.md), use **Download** (`.ipynb`) to save the week's notebook into your course folder, then open it in **VS Code** (selecting the `.venv` kernel) or with `jupyter notebook`.
4. Run the setup cell. It creates `foodbridge_kit/` (and your `my_foodbridge/` or `my_app/` folder) right next to the notebook.

## The final project at home (optional)

- **Track A (`my_foodbridge/`):** to run your kit folder outside a notebook, download `my_foodbridge` from Google Drive, unzip it, open a terminal inside `my_foodbridge/`, and run `python app.py` (`python3` on Mac or Linux), then type `1`, `2`, `3`, `4` or `q` (plus `6` if your extension added choice `"6"`). (The kit's `bridge.start_web` runs inside a notebook.) The [FoodBridge kit ZIP](/downloads/foodbridge_kit.zip) is the reference system with the default settings.
- **Track B (`my_app/`):** to run `tests.py`, `menu.py`, or a Gradio, Streamlit or tkinter screen on your laptop, follow [Your own PC](LOCAL_SETUP.md).

## When something goes wrong

Most problems have a quick fix. Find what you see in the table and do what it says.

| What you see | What to do |
|---|---|
| `NameError: name 'bridge' is not defined` | Run the setup cell first. |
| A name you defined is "not defined" | Run the cell that defines it, or use **Restart session and run all**. |
| A check shows ❌ | Read the 💡 hint under it. The check never stops your notebook; fix and run again. |
| `⚠️ your … fell back to the default` | Your function crashed or returned something unexpected; the system used its own rule. Read the message. |
| `bridge.show()` marks a file with `🔧` (model version) | Either that file is not in `my_foodbridge/` yet, or it has a Python error. Check the problem note in `bridge.show()`, check that you saved the file in `my_foodbridge/` (**Ctrl+S** / **Cmd+S**), and fix any syntax or contract error shown. |
| `my_foodbridge/` does not appear in the **Files** panel | Run the setup cell first, then click the **Refresh** button at the top of Colab's **Files** panel. |
| The setup cell shows a new version number | Fine: a newer course version was unpacked. Your `my_foodbridge/` folder was kept. |

Still stuck? See [questions and help](CONTRIBUTING.md).
