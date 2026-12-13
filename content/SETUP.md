# Setup

Read this page before you open your first notebook, and come back to it whenever a notebook will not run.

## Where will you work? Colab (default) or your own PC

You can complete the course in your web browser with **Google Colab** or offline on **your own PC**:

- **Colab** · Work in your own copy with a browser and Drive. Use one copy of Final Project across Weeks 7–10.
- **[Your own PC](LOCAL_SETUP.md)** · Install Python 3.10 or newer and use the same project folder in Jupyter, VS Code or a terminal.

You can switch later: [Your own PC](LOCAL_SETUP.md) shows how to move your folder between Google Drive and your laptop.

## Option A · Google Colab (default)

1. On the [course home](README.md), click **Open in Colab** for your week.
2. **File → Save a copy in Drive.** Do this first, every week. Changes you make before saving a copy can be lost.
3. Work in your copy (its name starts with "Copy of").
4. Run the preparation cells where indicated. Allow Drive access when you want to keep your work.
5. Work from top to bottom. Use **Shift + Enter** to run a cell.

**Things to know about Colab**

- For project notebooks, run only the indicated cells in order.
- Restart the session after editing imported modules. Run only the setup and launch steps you need.
- Weeks 1–8 build Campus FoodBridge in `my_foodbridge/`. Start an individual system for a different problem in Week 7. Keep one Final Project notebook and use `my_project/` for your own code and data.
- Colab currently uses Python 3.13 (checked in November 2026). The course works with any Python from 3.9 on, so a newer Colab version is fine.

## Option B · Your own PC

If you prefer working offline or running your files from a terminal or VS Code, follow **[Your own PC · Virtual environment setup](LOCAL_SETUP.md)**. In summary:

1. Install **Python 3.10 or newer** from [python.org](https://www.python.org/downloads/) (on Windows, tick **"Add python.exe to PATH"**).
2. Create one course folder, create and activate a virtual environment (`.venv`), and install [`requirements.txt`](/downloads/local/requirements.txt) (or run the optional one-click setup script on that page).
3. On the [course home](README.md), use **Download** (`.ipynb`) to save the week's notebook into your course folder, then open it in **VS Code** (selecting the `.venv` kernel) or with `jupyter notebook`.
4. Run the notebook in the parent folder containing your project.

## The final project at home (optional)

[PC · Gradio, CLI, Streamlit, tkinter](LOCAL_SETUP.md) · [Final Project](FINAL_PROJECT.md)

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
