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
- Weeks 1–3 use notebook cells. From Week 4, check which files were kept or created in `my_foodbridge/`.
- A saved notebook keeps the code you typed. A restart clears variables. Save your project files separately.

## Option B · Your own PC

If you prefer working offline or running your files from a terminal or VS Code, follow **[Your own PC · Virtual environment setup](LOCAL_SETUP.md)**. In summary:

1. Install **Python 3.10 or newer** from [python.org](https://www.python.org/downloads/) (on Windows, tick **"Add python.exe to PATH"**).
2. Create one course folder, create and activate a virtual environment (`.venv`), and install [`requirements.txt`](/downloads/local/requirements.txt) (or run the optional one-click setup script on that page).
3. On the [course home](README.md), use **Download** (`.ipynb`) to save the week's notebook into your course folder, then open it in **VS Code** (selecting the `.venv` kernel) or with `jupyter notebook`.
4. Run the notebook in the parent folder containing your project.

## Keep your work between weeks

| When | What to keep | Where it goes |
|---|---|---|
| Weeks 1–3 | Your weekly notebooks, especially the functions from Weeks 2 and 3 | Drive or one course folder on your PC |
| Weeks 4–6 | `rules.py` and `records.py`, then `data_model.py` and `lifecycle.py` | One `my_foodbridge/` folder |
| Weeks 7–8 | The same folder, now with a screen, actions, storage and a report | `my_foodbridge/` |
| Weeks 7–10 | One [Final Project notebook](notebooks/Final_Project.ipynb) for planning and review, plus the individual app | `final_project/` for your own code, fictional data and README |

**In Weeks 4–8** use the folder cells when you reach the case. The first connects the folder. The second keeps existing files and creates missing ones. Open the editor, save your changes and run Check. A starter with TODO comments still needs your work.

## When something goes wrong

| What you see | What to do |
|---|---|
| `check_step` or `check_work` is undefined | Run the first preparation cell, then your exercise and its Check. |
| Check gives a hint | Change your code, rerun the definition, then run Check again. |
| `ModuleNotFoundError` | Reconnect the folder. Open the notebook from the parent folder. Check spelling and the .py extension. |
| An old result after editing | Save the file tab. Restart the session, reconnect the folder and reimport. Read the path printed by `__file__`. |
| Drive could not connect | Download your work before disconnecting. Keep a backup before moving files. |
| A screen will not start | Close a previous demo and run the installation cell. Try the direct function call while you work. |

[PC setup and run commands](LOCAL_SETUP.md) · [Final Project](FINAL_PROJECT.md)
