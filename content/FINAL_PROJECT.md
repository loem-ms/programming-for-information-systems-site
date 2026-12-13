# Final project · Your FoodBridge app

In the Final you show **one working FoodBridge app that you can explain**: who uses it, how it works, the decisions you made in it, and how you know it works. You also hand in a short report. You do not start from nothing: you finish what you built in the course.

You choose **one of two tracks**. Both tracks show the same six features, use the same five parts and the same marks.

The [`Final_Project.ipynb`](notebooks/Final_Project.ipynb) notebook helps you **check, write up, pack and present** your work, for either track. It never changes a file you wrote.

*Campus FoodBridge is fictional. All organisations, people and numbers are invented.*

![The two tracks of the Final: Track A, the kit in my_foodbridge with one extension; Track B, your own app in my_app with its own screen; both show features F1 to F6](assets/diagrams/final_tracks.svg)

## Two tracks: choose one

| | **Track A · the kit** | **Track B · your own app** |
|---|---|---|
| Your folder | `my_foodbridge/`: your own Week 4–6 files, and the kit's files for the rest (📦) | `my_app/` from Weeks 7–8: `logic.py`, `tests.py` and a screen file |
| The screen | the kit's menu (`app.py`), `bridge.show(...)` and `bridge.start_web` | **Gradio** (`screen.py`, in Colab or on a PC). On your own PC you may use **Streamlit** (`screen_streamlit.py`) or **tkinter** (`screen_tk.py`). Another library only with the instructor's OK. |
| Part 3 is | **one extension** from the menu below (often a new choice `"6"`) | **the screen itself**: F1–F6 on your screen, with every rule kept in `logic.py` |
| Good for you if … | you want to spend your time on decisions and one extension | you want to build the whole app and its screen yourself |

**How to choose (Week 9).** Answer three questions honestly:

1. Does my `my_app/` from Weeks 7–8 run, and does `tests.py` pass? If not, Track A is safer.
2. Do I want to spend about 3 more hours on a screen, or on one extension and my decisions?
3. Can I explain every line of `screen.py` from Week 8, Session 3? If yes, Track B is open to you.

Neither track is "harder marks". The marks reward the same things in both: strong, explained decisions and tests that can fail, more than size.

## The six features (F1–F6)

Your app must show all six, whichever track you choose.

| | Feature | Track A: where it lives · how you show it | Track B: where it lives · how you show it |
|---|---|---|---|
| **F1** | the open offers, most urgent first | `rules.py` (`urgency`) and `report.py` (`most_urgent_first`) · menu choice `"1"` | `open_offers`, `urgency` · the list on your screen |
| **F2** | add an offer with input checks: errors are shown, nothing is saved | `data_model.py` (`clean_offer`) · `bridge.show("sheet")`, or the *Add* page of `bridge.start_web` | `add_offer` (`MIN_PORTIONS`, `MAX_PORTIONS`) · the add form, with one wrong input |
| **F3** | move an offer only by allowed moves | `lifecycle.py` (`can_move`) · `bridge.show("lifecycle")`, or the *Move* page of `bridge.start_web` | `move_offer` (`ALLOWED_MOVES`) · the move form, with one move that is not allowed |
| **F4** | the data survives a restart (it is saved to a file) | `storage.py` (📦), `saved/offers.json` · `bridge.show("history")` and menu choice `"4"` | `save_offers`, `load_offers` → `offers.json`; `log_event` → `history.txt` · stop the screen, start it again: the offers are still there |
| **F5** | a public view without private fields (no contact) | `report.py` (`PUBLIC_FIELDS`) · menu choice `"3"` | `public_rows` (`PUBLIC_FIELDS`) · the public board |
| **F6** | one summary (counts; a chart is optional) | `records.py` (totals) · menu choice `"2"` | `summary` · the summary on your screen |

## From Week 7 to Demo day

Weeks 9 and 10 have **no sessions**: each one is a single long class. Every step gives you material for the next one, so you never start the report from a blank page.

![The Final timeline: Weeks 7 and 8 build the mini app, Week 8 introduces the tracks, Week 9 the charter and the build studio with three checkpoints, about 3 hours at home, then Week 10: finish, report, code freeze, Demo day](assets/diagrams/final_weeks.svg)

| When | What you do |
|---|---|
| Weeks 7–8 | Build `my_app/` step by step, one new idea each session. End each week with three lines in your 📓 **project journal**: *What my app does now* · *One decision I made (and why)* · *One idea for my Final*. |
| Week 8, Session 3 | Meet the two tracks. |
| Week 9 (one long class) | **Review** Weeks 1–8. **Choose your track** and write your **charter** (below). Then the **build studio**: you work on your app, and the instructor signs three checkpoints: **CP1** F1–F3 run · **CP2** F4–F6 run · **CP3** three decisions and two tests drafted. Track B setup help is in the first 20 minutes of the studio. |
| Week 9 → Week 10 (about 3 hours at home) | Finish your app and your tests. Draft the report, including the reflection, from your journal and your charter. |
| Week 10 (one long class) | **Finish** (0:00–1:00): a clean run, tests pass, rows for your verification log. **Report** (1:00–1:40): complete `README.md`. **Code freeze at 1:40: submit your zip.** **Demo day** (from 1:50). |

### The charter (Week 9)

Half a page, written in class. It is your plan, and the first draft of your report.

1. **My track, and why.** A or B, in one or two sentences.
2. **Who uses my app, and what each person needs.** For example the coordinator, a volunteer, a partner, a donor, anyone in the canteen.
3. **My three decisions so far.** The setting or constant, my value, and the evidence I have (or still need).
4. **My extension (Track A) or my screen (Track B), and two tests.** For each test: the input, and the answer I expect.
5. **A first drawing of my app.** The people, the files, and how the data flows between them. Pencil and paper is fine.

## The five parts

All five parts are required. Each one is small.

| Part | Track A · the kit | Track B · your own app |
|---|---|---|
| **1 · It runs** | `bridge.check("all", folder="my_foodbridge")` shows ✅ for the parts you wrote; F1–F6 shown with the menu and the views | F1–F6 work on your screen; your zip runs on a fresh runtime; `tests.py` passes |
| **2 · Decisions with evidence** | three settings you changed (the 🧭 lines of `check("all")`) | three named constants in `logic.py` that you chose |
| **3 · Extension or screen, and tests** | one extension, with two tests in `tests.py` that can fail | the screen (logic and screen kept apart), with two tests on `logic.py` that can fail |
| **4 · The report** | `README.md`, eight headings | the same eight headings, plus two short ones about the library |
| **5 · Demo day** | 3 minutes, a live change with a prediction, one question | the same |

Your marks come from what **you** wrote, decided and can explain. A small app with strong, well-explained decisions and two good tests scores higher than a big one with weak reasons.

## Part 1 · It runs

**Track A.** `bridge.show(fill_gaps=True)` copies the kit's file (📦) for any Week 4–8 file you do not have, so your system always runs. Then `bridge.check("all", folder="my_foodbridge")` must show ✅ for the parts you wrote, and no ⚠️ file problem. Seeing 📦 on `storage.py` and `report.py` (`7` or `8 of 15 parts`) is normal: in Weeks 7–8 you built `my_app/` instead, so Part 1 marks your own Week 4–6 parts. Show F1–F6 with `bridge.show("app", script=["1", "2", "3", "4", "q"])` and the views in the table above (add `"6"` if your extension added a choice).

**Track B.** Your screen shows F1–F6. `tests.py` passes. And your app runs **from your zip on a fresh runtime**: unpack it, run the tests, start the screen. The notebook has a cell that does this check for you. On your own PC, see [running your app on your own PC](LOCAL_SETUP.md).

## Part 2 · Decisions with evidence

You need **at least three** decisions:

- at least one about **privacy** (`PUBLIC_FIELDS`) or **input checks** (for example `MIN_PORTIONS`, `MAX_PORTIONS`, `CATEGORIES`);
- at least one **backed by data**: a number from `semester.csv` (Weeks 5–6) or from your own history, and where it came from;
- every one with a row in your decision log.

**Track A: your settings.** The 🧭 lines of `check("all")` list the settings that differ from the defaults (`SYSTEM_NAME` does not count).

| Setting | File | The question it answers |
|---|---|---|
| `TEAM_PICKUP_MIN_PORTIONS` | `rules.py` | When does an offer need a team instead of one volunteer? |
| `URGENT_HOURS` · `SOON_HOURS` | `rules.py` | How few hours left make an offer urgent, or soon? |
| `REQUIRED_FIELDS` · `CATEGORIES` | `data_model.py` | Which fields must every offer have? Which kinds of food do we accept? |
| `MIN_PORTIONS` · `MAX_PORTIONS` | `data_model.py` | What is the smallest offer worth a trip, and the largest we can carry? |
| `REJECT_IF_HOURS_LEFT_BELOW` | `data_model.py` | How late is too late to accept an offer? |
| `REQUIRE_APPROVAL` | `lifecycle.py` | Must a coordinator approve before pickup? |
| `LOG_EVENTS` | `storage.py` (📦) | What does the history keep? |
| `PUBLIC_FIELDS` | `report.py` (📦) | What may anyone in the canteen see? |

You may change a setting in a 📦 file too: it still counts as your decision.

**Track B: your constants.** Every rule and number lives in `logic.py` as a named constant. A decision is a constant you gave a new value (different from Week 8), or a new constant you added, for example a new input rule.

| Constant (`logic.py`) | Week 8 value | The question it answers |
|---|---|---|
| `MIN_PORTIONS` · `MAX_PORTIONS` | 1 · 200 | What is the smallest offer worth a trip, and the largest we can carry? |
| `URGENT_HOURS` | 3 | How few hours left make an offer urgent? |
| `PUBLIC_FIELDS` | `["id", "food", "portions", "status"]` | What may anyone in the canteen see? |
| `ALLOWED_MOVES` | new → approved or rejected · approved → picked_up or cancelled · picked_up → delivered | Which moves make sense? |
| `OPEN_STATUSES` | `["new", "approved", "picked_up"]` | Which offers still need work? |

Change a value in the **Files** panel: open the file, change the value, and save (**Ctrl+S** / **Cmd+S**).

### The decision log

One row per decision, in your `README.md`, with six columns:

| Setting (file) | My value (default) | An alternative | Why I chose it | Evidence (data / where from) | Who is affected / the tradeoff |
|---|---|---|---|---|---|
| `URGENT_HOURS` (`rules.py` or `logic.py`) | 4 (3) | keep 3 | volunteers should go sooner to short-notice offers | offers with 3 hours or less: 29 of 103 cancelled (28%), others 14 of 301 (5%) (`semester.csv`) | volunteers make more urgent trips; if everything is urgent, nothing is |

**Weak:** "`URGENT_HOURS` = 4, because the data said so." **Strong:** the row above. A strong row names a value, a real alternative, a reason tied to people or data, the evidence (a number, or a person's request, and where it came from), and who gains and who loses.

## Part 3 · Extension (Track A) or screen (Track B), and tests

### Track A · one extension

Choose **one**. It lives in your own files, the kit's checks stay ✅, and you can explain every line.

| Extension | Where the code goes | How you see it |
|---|---|---|
| **A new rule or field, with its check** (Week 5 or 6 Go further) | `data_model.py` (`clean_offer`) or `lifecycle.py` (a new state such as `returned`) | `bridge.show("sheet")` or `bridge.show("lifecycle")` |
| **A volunteer view** | `app.py`: `VOLUNTEER_FIELDS`, `volunteer_row(record)`, and choice `"6"` | `bridge.show("app", script=["6", "q"])` |
| **A summary per status** | `app.py`: a function such as `status_counts(records)`, and choice `"6"` | `bridge.show("app", script=["6", "q"])` |

Your `app.py` starts as the kit's menu: first run `bridge.show(fill_gaps=True)` (so `storage.py` and `report.py` are in `my_foodbridge/`), then copy the `app.py` starter from `Final_Project.ipynb` §3 into `my_foodbridge/app.py` once (`fill_gaps` does not create `app.py`). A new choice `"6"` goes into `handle_choice`, your `MENU` line must mention it, and your two extension tests (`def test_...():`) go in `my_foodbridge/tests.py`.

- **A new rule or field.** *Example:* a contact, when it is given, must contain `"@"`; or a new state `returned` (`"picked_up": ["delivered", "returned"]`). *Test:* one input your rule refuses, and one just on the other side of the line that is still accepted. A new field must be **optional**: the kit's own test rows do not have it.
- **A volunteer view.** *Example:* `VOLUNTEER_FIELDS = ["id", "donor", "food", "portions", "hours_left"]`; choice `"6"` lists the open offers, most urgent first, one volunteer row each. *Test:* `volunteer_row` returns exactly your fields, and the contact is not among them.
- **A summary per status.** *Example:* choice `"6"` prints *"new: 1 · approved: 1 · delivered: 1 · rejected: 1"*. *Test:* the counts for the four sample records, worked out by hand **before** you run; an empty list gives an empty summary, not a crash.

Want to build a whole screen? That is Track B.

### Track B · the screen

Your screen file shows F1–F6. The rules for Track B:

- **Every rule and number lives in `logic.py`** as a named constant. The screen file holds **no rules**: no `if portions > 200`, no list of public fields. It calls your functions and shows what they return.
- **`tests.py` tests `logic.py`**, not the screen.
- **You can explain every line**, including each library call: what it shows, and which of your functions it calls when a button is pressed.
- **AI help is allowed and declared** in your report, as in the rest of the course.

Gradio (`screen.py`) works in Colab and on a PC. Streamlit and tkinter run only on your own PC: see [running your app on your own PC](LOCAL_SETUP.md).

### Two tests that can fail (both tracks)

`tests.py` has **at least two tests of your own** for Part 3: Track A tests the extension, Track B tests `logic.py` (for example your decisions, or what your screen's buttons call). Each test checks one answer you worked out by hand, and at least one tries a **boundary** or an odd input. Write tests with your constants (`URGENT_HOURS + 1`, not `4`), so they still pass when you change a decision.

**Prove that a test can fail.** Break your code on purpose once: remove an `if`, add `"contact"` to the fields, or change one number. Run the tests and see ❌. Put it back and see ✅. Both results go in your verification log.

## Part 4 · The report (`README.md`)

About two pages, in the `README.md` of your folder, with these headings in this order. The notebook has a starter you can copy, and a cell that checks your headings.

| Heading | What you write |
|---|---|
| **A drawing of my system** | the people, your files, and how the data flows between them (your charter's drawing, improved) |
| **What each user sees** | for each person: what they need, where they see it, what they must **not** see; one line on how to run your app |
| **My decisions (decision log)** | three rows, six columns (Part 2) |
| **My extension** (A) or **My screen** (B) | what it does, for whom, why, where the code is, and how its two tests work |
| *Track B only:* **Which library and why** | the library you chose, and one reason (for example: it runs in Colab) |
| *Track B only:* **What the library does and what I wrote** | what the library does for you (the page, the buttons), and what you wrote yourself (the rules, the functions it calls) |
| **How I verified it (verification log)** | dated rows, five columns (below) |
| **How I used AI and what I checked** | the tool, what you asked, what you checked and how, what you changed. No AI? Say so, and name one piece of code you checked anyway. |
| **Two known limits** | two things your app does not do or does not know, honest and specific |
| **Reflection** | 150–250 words, written before the code freeze (prompts in the notebook) |

**The drawing.** Draw on paper and take a photo, or use any drawing tool. Put the picture into your folder (for example `drawing.jpg`): upload it with the Google Drive app, or drag it onto your folder in the **Files** panel. Show it in the report with one line: `![A drawing of my system](drawing.jpg)`. A drawing in text is fine too.

**The verification log** (five columns):

| Date | What I checked | How | Result | What I changed |
|---|---|---|---|---|
| (date) | my tests | the check cell of the Final notebook | ✅ 9 tests | my urgency test used the number 4; I rewrote it with `URGENT_HOURS` |

Five required rows:

1. **All checks pass:** `check("all")` (A) or `tests.py` (B): what it showed, and what you fixed.
2. **A clean run:** Runtime → Restart session, then run the setup cell and the Track A cells in sections 1, 4 and 5 (A), or your zip on a fresh runtime (B).
3. **A test can fail:** what you broke on purpose, the ❌, and the ✅ after you put it back.
4. **A decision reaches the screen:** change one setting or constant, watch the menu or your screen change, change it back.
5. **A review of AI code:** code an AI wrote for you, or the code from research task R6. What did you find, and what did you change?

## Part 5 · Demo day

![Demo day for both tracks: three minutes with your drawing and your running app, then a live change in six steps, then one question](assets/diagrams/final_demo.svg)

**Your poster** is your drawing next to your running app: `bridge.show("gallery")` (Track A) or your screen (Track B).

**The 3 minutes:**

| Time | What to say and show |
|---|---|
| 0:00–0:30 | **The people:** who uses your app, and what each person needs (your drawing). |
| 0:30–1:15 | **One offer's journey:** from the door to the public board, file by file (A); from your screen to `logic.py` to `offers.json` and back (B). |
| 1:15–2:00 | **Your decisions:** two of the three. The value, the alternative, who is affected. One came from data. |
| 2:00–2:45 | **Your extension or your screen:** show it working, and name the test that would catch a bug in it. |
| 2:45–3:00 | **One limit,** and your next step. |

**The live change (about 2 minutes):** the instructor asks for one small change. You say which file and which name, **predict** what will change (and what will not), edit and save, run again, and explain any difference from your prediction. Then you change it back.

**One question (about 1 minute):** about any line, test or decision you handed in.

| | Example live change | What should happen |
|---|---|---|
| **Track A** | *"Hide the category from the public."* | `PUBLIC_FIELDS` in `report.py`: the category column disappears from the public board (choice `"3"`). |
| **Track A** | *"Urgent means one hour more."* | `URGENT_HOURS` in `rules.py`: from 3 to 4, F004 turns from soon to urgent; your tests, written with the constant, still pass. |
| **Track B** | *"Urgent means one hour more."* | `URGENT_HOURS` in `logic.py`: from 3 to 4, F004 (4 hours left) turns urgent on your list; the screen file does not change; your tests still pass. |
| **Track B** | *"Hide the food from the public."* | remove `"food"` from `PUBLIC_FIELDS` in `logic.py`: the food column disappears from your public board. If your screen breaks, it held a copy of the fields: which line? |

**Before your turn:** the setup cell of the Final notebook has run; the **Files** panel is open at your folder; the Demo-day cell of your track is ready to run; your drawing is at hand. In a large class you may give your 3 minutes to a small group of classmates first, then do the live change and the question at the instructor's desk.

## What you hand in

**One zip, at the code freeze (Week 10, 1:40).** This is your one submission: the report, with its reflection, is the `README.md` inside it.

- **Track A:** your `my_foodbridge/` folder: your `.py` files (`rules`, `records`, `data_model`, `lifecycle`, `storage`, `report`, `app`), `tests.py`, `README.md`, your drawing, and `saved/offers.json`.
- **Track B:** your `my_app/` folder: `logic.py`, `tests.py`, your screen file (`screen.py`, `screen_streamlit.py` or `screen_tk.py`), `offers.json`, `README.md`, and your drawing (and `menu.py` and `history.txt` if you have them).

The notebook packs the zip for you. The notebook creates `my_foodbridge_submission.zip` (Track A) or `my_app_submission.zip` (Track B). Download **only your track's** zip, and rename it to the class file name (for example `Final_<StudentID>.zip`) before emailing. Email it to [submit.progmis@gmail.com](mailto:submit.progmis@gmail.com) with the subject line announced in class. After the freeze you present the folder you submitted.

## Marks (proposed)

The Final project is **30% of the course**. The points below are **proposed** and await university confirmation. They are the same for both tracks.

| Part | Points (of 100) | Full marks look like (Track A) | Full marks look like (Track B) |
|---|---:|---|---|
| **1 · It runs** | 25 | the parts you wrote are ✅, F1–F6 shown, the zip is complete, no ⚠️ | F1–F6 work on your screen, the zip runs on a fresh runtime, `tests.py` passes |
| **2 · Decisions with evidence** | 20 | three changed settings (🧭), one on privacy or input, one backed by a number; each log row specific | three constants in `logic.py` you chose, the same conditions; each log row specific |
| **3 · Extension or screen, and tests** | 20 | the extension works in its view; two tests that pass and can fail (proved) | the screen shows F1–F6 with no rules in it; two tests on `logic.py` that pass and can fail (proved) |
| **4 · The report** | 15 | the eight headings; a clear drawing; dated verification rows; honest AI use and limits; a real reflection | the same, plus the two library headings |
| **5 · Demo day** | 20 | the app as a whole, the live change with a prediction, the question in your own words | the same |

**Minimum to pass the Final:** all five parts done: the app runs, three decisions with log rows, an extension or a screen with two tests, a report with all its headings, and your Demo-day turn.

## AI and integrity

- You may use an AI assistant in the Final project. Write in your report what it wrote and how you checked it.
- You must be able to explain **every line** you hand in. For library code (Track B) that means: what each line asks the library to do, and which of your functions it calls. You do not need to know how the library works inside.
- At Demo day the live change and the question show whether you understand your app. Work you cannot explain is marked only as far as you can explain it.
- Share ideas and help classmates; do not share files or complete answers. Two students may choose the same extension or library; each one writes and explains their own.
- See [assessment](ASSESSMENT.md) for the course rules on AI tools and fairness.
