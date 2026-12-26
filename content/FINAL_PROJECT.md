# Final Project · Build your own information system

You will make a small app that keeps a list and helps one person decide something. The [Final Project notebook](notebooks/Final_Project.ipynb) guides you in ten steps: which file to open, which lines to change and how to look at your screen. Save your own copy in Week 7 and keep using it through Week 10. Use invented data only.

| Milestone | Finish | Before |
|---|---|---|
| M1 | Steps 1 and 2 | Week 8 |
| M2 | Step 3, and feedback on your plan | the end of Week 8 |
| M3 | Steps 4 and 5 | Week 9 |
| M4 | Steps 6 to 9, and the partner test in step 10 | the end of Week 9 |
| M5 | The tests in step 10, and a first version of your report | Week 10 |
| M6 | Your ZIP, report and slides, and your presentation | in class, Week 10 |

## What to hand in

Send three files in one email to the [course submission address](COURSE_LINKS.md) by 1:40 from the start of the Week 10 class. The same rules fit on one page: [What to hand in (PDF)](/downloads/Final_Hand_In.pdf).

| File | What it is |
|---|---|
| `Report_<StudentID>.pdf` | Your report, five pages or fewer |
| `Final_<StudentID>.zip` | Your app |
| `Slides_<StudentID>.pdf` | Three to five slides for your presentation |

### The report

| Part | Write about | Pages |
|---|---|---:|
| 1. Motivation | Who is this for? Why did you choose this topic? | ½ |
| 2. Problem | How do they do it now, and what goes wrong? What must they decide? | ½ |
| 3. Design | Your screen and the path from a click to a saved record. Which choice did you make, and why? | 1 |
| 4. Information | What does one record hold? Why does the app need each value? What do you leave out? | 1 |
| 5. Discussion | Did the app solve the problem? What is your evidence? What can it not do yet? | 2 |

Part 5 matters most. Use your partner's test and your own seven tests as evidence. If part of the problem is still there, say so and explain why. Put your name and student ID on the first page, and say which code or AI help you used.

### The ZIP

If you work in Colab, the ZIP cell in step 10 makes the file. Rename it and open it once to check it. If you built your app in another way, put its whole folder in one ZIP and add a short `README.md` that says how to start the app. Do not include personal records or passwords.

### The slides

Show the problem, your design, the information you keep, and whether it worked. You can make the slides during the first half of the Week 10 class.

## Present

Presentations take the second half of the Week 10 class. You have six minutes.

| Minute | Show |
|---|---|
| 0–2 | Slides: who has the problem, what it is, and how you designed the app |
| 2–4 | The app: add a record, enter a bad value, and read the report |
| 4–5 | Slides: did it solve the problem? What would you change? |
| 5–6 | Answer one question about your code |

## Choose a topic

Think of a list someone keeps on paper or in a phone. What do they need to decide when they read it? The notebook uses a class trip as its example, so choose something else. Personal expenses is a good first choice.

| Topic | One record has | It helps someone decide |
|---|---|---|
| Personal expenses | An item, its price in riel, a category | Can I buy this now, or should I wait? |
| Tasks | A task, the days left, a subject | What must I do first? |
| Student scores | A student, a score, a class | Do we need a review class? |
| Shop stock | A product, how many are left, a shelf | What should I order? |
| Café orders | A drink, its price in riel, a size | Which orders get the discount? |
| Library loans | A book, the days late, the borrower | Who needs a reminder? |

You can use your own idea. Each record needs one name and one whole number. The other values are up to you.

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
7. Restart Python, run the two cells at the top and show the app. Your changes should still be there.

## How it is marked

The marks are proposed and add up to 100.

| Part | Step | Points |
|---|---|---:|
| **The app** | | **50** |
| F1 Add a valid record with its own ID | 4 | 5 |
| F2 Show the saved records with clear labels | 3, 4 | 5 |
| F3 Edit only the chosen record | 6 | 5 |
| F4 Remove or cancel a record | 7 | 5 |
| F5 Find the records again after a restart | 4 | 5 |
| F6 Refuse bad input, save nothing and explain why | 5 | 5 |
| F7 Apply one rule and show its effect | 9 | 5 |
| F8 Report one correct number with its unit | 8 | 7 |
| Python: clear names, functions, rules kept apart from the screen | 4–9 | 5 |
| Someone else can use the app and see the result | 10 | 3 |
| **The report** | | **40** |
| Motivation and problem | 10 | 8 |
| Design | 10 | 8 |
| Information | 10 | 8 |
| Discussion: did it solve the problem? | 10 | 16 |
| **The presentation**: slides, the running app and a question about your code | 10 | **10** |

You can earn all 100 with the ten steps. An app made another way, such as a text menu or Streamlit, is marked with the same table.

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
