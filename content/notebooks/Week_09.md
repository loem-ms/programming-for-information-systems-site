# Week 9 · Work on your own app

Today is practice time. Open your saved copy of the [Final Project](Final_Project.ipynb) and continue from the step where you stopped. There is no other notebook this week. Use this page when you need a hint.

| Session | Aim |
|---|---|
| 1 | Edit and remove work (steps 6 and 7) |
| 2 | The report and the suggestion work (steps 8 and 9) |
| 3 | A partner tests your app, and you fix one thing |

Not sure where you are? Run the **Where am I?** cell at the top of your notebook. If you are still on step 3 or 4, that is fine. Finish it first, because the later steps need it.

## Which file do I open?

![A sketch of the screen and the three files, with the step number for each part](../assets/screens/final_map.png)

If you want to change what people see, open `app.py`. If you want to change what happens after a click, open `actions.py`. The checks, the report and the suggestion are in `rules.py`.

## The app does not open

Read the message under `show_app()`. It names a file, and often a line. Open that file, repair one thing, save and run the cell again.

| The message says | Try this |
|---|---|
| `typing mistake near line 14` | Look at line 14 and the line above it. Is a bracket, comma, colon or quotation mark missing? |
| `IndentationError` or `unexpected indent` | Start the line at the same distance from the left as the line above it. |
| `NameError` | The same name is spelled in two ways, such as `group` and `Group`. |
| `app.py sends 3 values to add` | The names in `inputs=[...]` and the names after `def add` must match, in the same order. |
| `The table has 4 headings` | `show` in `actions.py` needs one value for each heading. |
| `A saved record has no value called` | Your older records do not have the new box. Run `fill_in` with its name and a value. |
| `TypeError` | You may be joining a number to words. Write `str(total) + " riel"`. |

If you cannot find the mistake in ten minutes, run `go_back()`. Your files return to the last time the app opened, and your records stay. Then make the change again in smaller parts.

## The app opens, but something is wrong

| What you see | Look here |
|---|---|
| My change is not on the screen | Did you save the file and run `show_app()` again? |
| "Changed" appears, but the table is the same | `edit` in `actions.py`. Is `storage.save(rows)` there, before `return`? |
| Every record changed | `edit` should change `row`, the one that `storage.find` gave you. |
| The report is too small | `return` is inside the loop. Move it left, to the same distance as `for`. |
| The suggestion never changes | Compare your limit with the number in the report. Add records until you pass it. |

## My topic is different from the example

The loop stays the same. Only the line inside it changes.

| You want | Write in `rules.py` |
|---|---|
| A total | `total = total + row["amount"]` |
| How many records | `count = len(rows)` |
| How many are low | `if row["amount"] < 5:` and under it `count = count + 1` |
| A total for one group | `if row["group"] == "A":` and under it `total = total + row["amount"]` |

Use your own names in place of `group` and `"A"`. If the list can be empty, try your app with no records too.

## Test with a partner

Give your partner one task: add a record, edit it, remove it and read the report. Stay quiet and watch. Write down where they stop. Change roles after 15 minutes.

Then fix one thing and ask them to do the same task again. Keep your notes in `testing.md`. You will need them for the discussion in your report.

## Before Week 10

Finish steps 6 to 9. Then begin your report. You can already write about your motivation, the problem, your design and the information you keep. [What to hand in](../FINAL_PROJECT.md) shows the five parts.
