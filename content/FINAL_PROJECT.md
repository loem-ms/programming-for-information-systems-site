# Final Project · Build your own information system

Open the [Final Project notebook](notebooks/Final_Project.ipynb) in Week 7. **Week 7** · In Colab, choose Save a copy in Drive. On PC, save one local copy. Keep using it through Week 10. Edit the answer cells as you go. Apply skills from FoodBridge to a different problem. Use fictional data and credit your sources. The base rubric totals **100 points**. Bonus work is optional.

| Milestone | When | Evidence |
|---|---|---|
| M1 | Before Week 8 | One-page idea |
| M2 | End of Week 8 | Feedback, design and sample data |
| M3 | Before Week 9 | First working version |
| M4 | End of Week 9 | Working app and partner feedback |
| M5 | Before Week 10 | App, checks and README |
| M6 | Week 10 | One ZIP and live presentation |

## M1 · Choose a topic (30–45 minutes)

**Recommended · Personal expenses.** Register an item in riel, edit it, remove it and reopen the list. Reject zero or negative amounts. A valid purchase might take spending over budget. Show total spending and remaining budget so a student can decide whether to postpone another purchase.

| Other topic | Main record | Rule and useful report |
|---|---|---|
| Tasks | Task | Flag late tasks and count unfinished work |
| Student scores | Score | Apply a pass threshold and calculate the pass rate |
| Inventory | Product | Flag low stock and count orders needed |
| Café | Order | Apply a discount and report sales |
| Library | Loan | Flag overdue returns and count reminders |
| Appointments or rooms | Booking | Refuse overlaps and report free slots |

You may propose another topic. Keep one user, one kind of record and one decision. Bring your idea to class. No coding due for M1.

**My proposal**

- System name and problem …
- User and task …
- Fields and units …
- Actions the user can take …
- One input to reject …
- One rule and a report that guides a decision …

## M2 · Review and design in Week 8

**My review notes** · One question I received … A suggestion I will adopt or decline, and why … One feature I can drop …

**My design** · Sketch the path from input to saved record to report. Give a sample row, an ID strategy, a valid change, an invalid change and the expected output. List the controls you need. Keep a copy of the design in README.md.

### Set up your project

Run the connection cell each session. In Colab allow Drive access. In Files, find `my_project`. On PC keep the Final, Week 9 and Week 10 notebooks together in the **same parent folder** beside `my_project`. Check the printed path. If you expected files and see an empty folder, check the location before you continue.

For the starter, run `start_project()` once. It creates missing files and preserves your edits. An earlier layout can look different. Keep your existing `app.py`. If you built your own app, skip the starter and follow your launch steps.

The single-user starter runs in Colab or locally with Gradio. From the parent folder on PC use `python -m pip install gradio` and `python -m my_project.app`. A CLI, Streamlit, tkinter or other working interface can earn the same marks.

## M3 · First working version (1.5–2.5 hours)

| File | Provided | Your work |
|---|---|---|
| app.py | Form, actions and table | Adapt the title, fields, column names and units to your topic |
| views.py | Layout and feedback styles | Use as provided |
| records.py | ID, find and add | Plan edit and removal by ID |
| rules.py | Blank name and integer checks | Choose valid values for your topic |
| storage.py and data.json | Load and save a list | Prepare five fictional rows |
| reports.py | Function heading | Decide what you will measure |
| README.md | Prompts | Record your design and run steps |

An empty list is normal on the first run. Launch Gradio in the notebook. Choose **Add**, enter Lunch and `5000`, then click **Run**. Note the ID in **Saved records**. Try a blank item. Choose **List → Run** and confirm the rejected row is absent. Close and reopen the app, then check the ID again. Adapt this example to your topic.

Choose an action first. **Add** asks for item and amount. **Edit** also needs the ID. For **Remove**, enter the same ID twice. **List** reads the saved table. At M3, Add and List work. The other actions, Report and Suggested action can still show prompts for Week 9. Complete the range check in `rules.py` for your topic. A valid purchase that exceeds a budget should still be saved.

**My first version** · A saved ID … A rejected value … What I found after restart …

## M4 · Build and improve in Week 9

Finish F3, F4, F6, F7 and F8. Find the TODO comments. A change must reach the file. Read the checks for `"Updated"` and `"Removed"` in app.py before changing the return values. Use the same fields in your data, form and report.

**My user test** · Task I gave a partner … Where they paused … What I changed … Result when they tried again …

## M5 · Finish before Week 10 (2–3 hours)

Review the rubric. Move your proposal and feedback into README.md. Complete the checks below. Keep a backup and rehearse.

Use the [Final Project notebook](notebooks/Final_Project.ipynb) for setup, development and packaging.

### Proposed assessment · 100 base points

| Area | Points | Evidence for full credit |
|---|---:|---|
| F1 Create | 8 | Add a valid row with a unique ID. |
| F2 Read | 8 | List saved records with clear labels. |
| F3 Update | 8 | Change only the selected record. Keep its ID. |
| F4 Delete or cancel | 8 | Remove or cancel the chosen row. Explain its effect on the report. |
| F5 Persistence | 8 | Reopen the saved records after restarting. |
| F6 Validation | 7 | Explain a rejected input and preserve the data. |
| F7 Business rule | 8 | Apply one rule to valid data and show its effect. |
| F8 Reporting | 10 | Calculate one correct measure with units and explain a decision. |
| Python | 10 | Use readable names and reusable functions. Keep rules separate from controls. |
| Usability | 5 | A user can complete the main task and see the result. |
| Proposal, design and README | 10 | Identify a user, data and workflow. Document feedback, startup and checks. |
| Presentation and understanding | 10 | Demonstrate, explain the code, make a small change and answer a question. |

F1–F8 total **65 points**. Python, usability, documentation and the presentation total **35**. Each area earns credit separately. You can earn **100/100** with the starter, a simple text menu or Gradio. Manual verification is enough. Charts, databases, AI services, extensions and automated tests are optional.

### Optional bonus · up to 15 points

| Improvement beyond the basics | Maximum |
|---|---:|
| Useful extra functionality such as export or undo | 4 |
| Further reporting such as a comparison over time | 3 |
| User support such as Khmer labels or accessibility | 3 |
| Technical improvement such as useful automated tests or recovery | 3 |
| Original solution to a specific user problem | 2 |

Demonstrate and explain each improvement. Count it once. Basic and bonus scores are recorded separately. The proposed calculation adds bonus to the base and applies the university's grade cap. At a cap of 100, 85 + 5 gives 90 and 100 + 12 stays 100 with 12 bonus recorded.

### Manual verification · full credit without writing tests

Use a fresh copy and fictional data. Record expected and actual results in README.md.

1. Keep two fictional rows with different IDs. Add one of them now and note both IDs.
2. Reject a blank or invalid value. The list and file must stay unchanged.
3. Edit the first row. Keep its ID and check the other row is unchanged.
4. Try a missing ID. Then remove or cancel the second row so you can verify both changes after restart.
5. Trigger your business rule on valid input. Show the opposite case too.
6. Compute the report by hand and compare it with the app. Explain which action follows.
7. Close and reopen the app. Verify the saved change and the removal. Try an empty list on a disposable copy.

### Submit one ZIP

Save all editor tabs first. Copy your proposal, design and feedback notes into `my_project/README.md`. Include your run command, dependencies, verification, one limitation, reused code and AI use (or none). Include your own code and fictional data. Exclude personal records, credentials and unrelated files. Your working notebook stays with you.

The packer checks Python syntax, JSON and ZIP integrity. Check for your code, README and data in the printed list. If an asset is missing, ZIP the folder manually. Extract the ZIP in a fresh directory and follow the README. Download the latest ZIP from Files in Colab or find it beside the notebook on PC. Rename it `Final_<StudentID>.zip` and email it to the [course submission address](COURSE_LINKS.md) with the announced subject by 1:40 from the start of class. Use a separate copy for your demo.

### Demo day · six minutes

| Time | Show |
|---|---|
| 0–1 | The user, the problem and what they need to decide |
| 1–3 | A saved record, a refused input and the report in the running app |
| 3–4 | One design choice and its effect |
| 4–5 | Predict, change a label or threshold, show the result and restore it |
| 5–6 | Answer one question about your own code |

A basic design choice is enough. You do not need a bonus feature to earn full demo marks.
