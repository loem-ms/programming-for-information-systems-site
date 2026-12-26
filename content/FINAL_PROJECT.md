# Final Project · Build your own information system

You will make a small app that keeps a list and helps one person decide something. Everything you need is in one notebook with ten steps: [Final Project notebook](notebooks/Final_Project.ipynb). Save your own copy in Week 7 and keep using it through Week 10. Use invented data only.

| Milestone | Finish | Before |
|---|---|---|
| M1 | Steps 1 and 2: choose a topic and write a short plan | Week 8 |
| M2 | Step 3: put your name on the app, and get feedback on your plan | the end of Week 8 |
| M3 | Steps 4 and 5: refuse bad input and save five records | Week 9 |
| M4 | Steps 6 to 9: edit, remove, report and suggest. Test with a partner. | the end of Week 9 |
| M5 | Step 10: seven tests and your notes | Week 10 |
| M6 | One ZIP and a six-minute demo | in class, Week 10 |

## Choose a topic

Think of a list someone keeps on paper or in a phone. What do they need to decide when they read it? The notebook uses a class trip as its example, so choose something else. Personal expenses is a good first choice.

| Topic | One row has | It helps someone decide |
|---|---|---|
| Personal expenses | An item and its price in riel | Can I buy this now, or should I wait? |
| Tasks | A task and the days left | What must I do first? |
| Student scores | A student and a score | Do we need a review class? |
| Shop stock | A product and how many are left | What should I order? |
| Café orders | An order and its price in riel | Which orders get the discount? |
| Library loans | A book and the days late | Who needs a reminder? |

You can use your own idea if one row needs only a name and a whole number.

## If you have already started

An app from the earlier notebook still works and is marked in the same way. The set up cell does not change it. Finish it, or run `move_to_new_steps()` to start the ten steps with the same records. Your earlier app is then kept in a second folder.

## Test the app

You do not need to write automatic tests. Do these by hand and write down what you see.

1. Add a record and note its ID.
2. Enter a bad number. Nothing should be saved.
3. Edit the record. Its ID and the other rows should stay the same.
4. Try to edit an ID that does not exist.
5. Remove a record.
6. Work out the report by hand. Then see the suggestion on both sides of your limit.
7. Restart Python, run **Set up** and open the app. Your changes should still be there.

## Send one ZIP

The last step joins your plan and notes into `README.md` and makes the ZIP. Rename it `Final_<StudentID>.zip`, open it once to check it, and email it to the [course submission address](COURSE_LINKS.md) by 1:40 from the start of the Week 10 class. Do not include personal records or passwords.

## Prepare your demo

You have six minutes. Use a second copy of the project, so the version you sent stays the same.

| Minute | Show |
|---|---|
| 0–1 | Who uses the app and what they need to decide |
| 1–3 | A saved record, a refused input and the report |
| 3–4 | One choice you made and why |
| 4–5 | Change a label or your limit. Say what will happen first, then show it. |
| 5–6 | Answer one question about your code |

## How it is marked

The marks are proposed and add up to 100.

| Part | Step | Points |
|---|---|---:|
| F1 Add a valid record with its own ID | 5 | 8 |
| F2 Show the saved records with clear labels | 3, 5 | 8 |
| F3 Edit only the chosen record | 6 | 8 |
| F4 Remove or cancel a record, and explain what changes in the report | 7 | 8 |
| F5 Find the records again after a restart | 5 | 8 |
| F6 Refuse bad input, save nothing and explain why | 4 | 7 |
| F7 Apply one rule and show its effect | 9 | 8 |
| F8 Report one correct number with its unit, and explain a decision | 8, 9 | 10 |
| Python: clear names, functions, rules kept apart from the screen | 4–9 | 10 |
| Someone else can use the app and see the result | 3, 10 | 5 |
| Plan and README | 2, 10 | 10 |
| Demo, and understanding your own code | 10 | 10 |

You can earn all 100 with the ten steps. An app made another way, such as a text menu or Streamlit, is marked with the same table. Keep its files in `my_project`, write your own `README.md` and use the ZIP cell.

### Extra points, if you want them

When all ten steps are ready, you can earn up to 15 more. Show each improvement in the demo and explain it.

| Improvement | Up to |
|---|---:|
| A useful extra action, such as export or undo | 4 |
| A further report, such as a comparison over time | 3 |
| Help for the user, such as Khmer labels | 3 |
| A technical improvement, such as your own automatic tests | 3 |
| An original answer to a real user's problem | 2 |

Extra points are recorded separately from the 100, and the university's limit on the final grade still applies.
