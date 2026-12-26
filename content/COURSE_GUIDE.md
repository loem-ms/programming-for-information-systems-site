# Course guide

## Why learn programming when AI can write code?

AI tools now write code quickly, and they get better every year. Some of their code is good. Some of it **runs but is risky**: it hides a rule in a magic number, loses a record, shows private data, or accepts input that should be refused.

So what is left for people to do? My answer is **responsibility**. Think of AI as a fast developer on your team. It can suggest the code, and even the design. But it cannot take responsibility for what the system does to people. When a system shows a private phone number, loses a record or sends food that is no longer safe, someone must take responsibility. That someone is the person who decided to use the code, or who chose the rules and the approach: the systems developer, or the manager. In your work, that person will be you.

Responsibility needs understanding. You cannot approve code you cannot read, or defend a rule you cannot explain. That is why this course still teaches Python: not so you can type code faster than an AI, but so you know what you are accepting. You learn enough Python to:

1. **Think** like a systems designer: who uses the system, what data it keeps, which rules it follows.
2. **Code** the small pieces yourself, so you understand how they work.
3. **Judge** code, your own or an AI's, as *good* or *risky*, using ten design principles.

*Mengsay Loem, instructor*

## The system you build: Campus FoodBridge

Before any system exists, offers arrive by phone and are written in a paper notebook. On one busy morning, that notebook fails. The phone keeps ringing — Sunrise Bakery has bread rolls that must be collected within two hours, a canteen has cooked rice, a market stall has vegetables — and the coordinator writes each offer down as fast as she can. By the time the page is full, a phone number has been written twice, one offer squeezed into the margin is lost, and nobody can tell what was promised to whom.

The course replaces that notebook, one part per week. This is the system you build to replace it:

A fictional university volunteer team collects surplus food from **donors** (bakeries, canteens, market stalls) and delivers it to **community partners** (a children's centre, a community kitchen, an elders' group).

![An information system combines people, data, rules, a process and outputs.](assets/diagrams/is_parts.svg)

- A donor makes an **offer**: what food, how many **portions**, and how many **hours left** before it must be collected.
- The system **checks** the offer at the door and refuses bad input with a clear message.
- A **coordinator** (a person, not the program) approves or rejects it and chooses a partner.
- Volunteers **pick up** and **deliver** the food. Every change is kept in a **history**.
- The coordinator sees a full report; the public sees a board with no private data.

Begin with everyday decisions. By Week 6 you can check a form, find one record and control a change. Weeks 7–8 turn those files into a working FoodBridge app. Apply the same skills to your own topic and demonstrate it in Week 10.

## Ten principles: the course in one table

Each principle is a habit of a responsible developer. Together they help you check a system before you accept it.

| Week | Principle | In one sentence |
|---|---|---|
| 1 | **Clear names and units** | Code is read by people: a name should say what a value means and in what unit. |
| 2 | **Explicit rules** | Name your numbers, cover every case, and test the boundary. |
| 3 | **One record per event** | A stable ID lets a person find the same record even after sorting. |
| 4 | **One function, one job** | Give a result back to the caller. Check what happens at the limit. |
| 5 | **Never trust input** | Check at the door, explain problems in plain words, change nothing when input is bad. |
| 6 | **Make wrong states hard to reach** | Allow only the moves that make sense; keep the rule next to the data. |
| 7 | **Never lose data** | Save safely, keep a history, and be able to explain what happened. |
| 8 | **Right information for the right person** | Honest numbers; private data kept private. |
| 8 | **Separate what changes from what stays** | Keep decisions (settings, rules) apart from machinery (storage, screens). |
| 8–10 | **Verify before you trust** | Tests, clean runs and code review, especially for code written by AI. |

Use the principles to explain a choice. For example, omitting a unit can make a correct total useless to the person booking transport.

## The ten weeks

| When | What to keep | Where it goes |
|---|---|---|
| Weeks 1–3 | Your weekly notebooks, especially the functions from Weeks 2 and 3 | Drive or one course folder on your PC |
| Weeks 4–6 | `rules.py` and `records.py`, then `data_model.py` and `lifecycle.py` | One `my_foodbridge/` folder |
| Weeks 7–8 | The same folder, now with a screen, actions, storage and a report | `my_foodbridge/` |
| Weeks 7–10 | One [Final Project notebook](notebooks/Final_Project.ipynb) for planning and review, plus the individual app | `my_project/` for your own code, fictional data and README |

| Week | Topic | Focus | Practical work | Decision or deliverable |
|---|---|---|---|---|
| 1 | [What is an information system?](notebooks/Week_01.ipynb) | Receipt and units | Compute a quantity and label it | What does the coordinator need to know? |
| 2 | [Rules and decisions](notebooks/Week_02.ipynb) | Comparisons and functions | Choose a pickup and priority | What happens at the limit? |
| 3 | [Records and data](notebooks/Week_03.ipynb) | Lists, records and loops | Find an ID and total portions | Which rows belong in the report? |
| 4 | [Functions you can trust · Your first files · **Midterm**](notebooks/Week_04.ipynb) | Parameters, return values and imports | Move two sets of functions into files | Individual midterm in Session 3 |
| 5 | [Checking input](notebooks/Week_05.ipynb) | Text, exceptions and validation | Send clean data to a rule | Which values should the user correct? |
| 6 | [Lifecycles](notebooks/Week_06.ipynb) | Lookups, totals and state changes | Connect four modules for one offer | Which changes are allowed? |
| 7 | [Files, modules and your first Gradio app](notebooks/Week_07.ipynb) | Files, CRUD and direct imports | Register and save an offer using Gradio | Research 6 and one-page proposal |
| 8 | [Finish FoodBridge and start your project](notebooks/Week_08.ipynb) | Review ideas and integrate the app | Finish FoodBridge, then spend 90 minutes on your system | First working version |
| 9 | [Develop your own system](notebooks/Week_09.ipynb) | Build, review and improve | Finish steps 6 to 9 and test with a partner | Begin the report |
| 10 | [Deliver and present](notebooks/Week_10.ipynb) | Finish the report and slides | Send three files by 1:40 | Present from 1:50 to 4:30 |

## How a week works

Each week lasts 270 minutes. From Week 7, keep one Final Project notebook alongside the weekly materials.

In the first six weeks, begin with a small everyday problem. Read a short example, change it and run the prepared Check. Then use the idea for FoodBridge. A Check gives a hint when a result is wrong. You can try again. Bring your own reasoning to the class discussion.

**Week 4** ends with the individual midterm. **Week 6** ends with four saved files working together. The next step is to save the records themselves and let a user change them on a screen.

In Weeks 7–8 use the prepared practice checks. Week 9 is a three-session development workshop. Week 10 ends with 160 minutes of presentations.

## Research tasks

Six short research tasks (5% each) take the course outside the notebook. In R1 and R2 you look at a real system you know. From Week 4, R3–R6 each teach you one programming concept before you need it, in four moves: **read** (a Python Basics section and one chapter of a free book), **ask** an AI about what stayed unclear, **check** one claim by running a tiny example, and **decide**: give your own view on a question that has no single right answer, such as *"Should a program crash, or keep going with a guess?"* There are no research tasks in Weeks 9–10. See [research tasks](RESEARCH.md).

## Your final project

Choose expenses, tasks, inventory or a problem of your own. Hand in a report of up to five pages, your app as a ZIP and a few slides. A simple working app can earn full marks. Optional improvements can earn up to 15 bonus points. [Final project](FINAL_PROJECT.md) · [Notebook](notebooks/Final_Project.ipynb)

## Using AI tools

You may use AI assistants to **explore and to ask questions**, except in the midterm and where a task says otherwise. In research tasks R3–R6 you read first, then ask an AI on purpose about what stayed unclear, and then you check what it said. Whatever you submit, you must be able to explain it: if you submit it, you are responsible for it, whoever wrote it. When an AI helps you, check at least one of its claims yourself and say how you checked. The course grades **understanding and judgement**, not the amount of code.
