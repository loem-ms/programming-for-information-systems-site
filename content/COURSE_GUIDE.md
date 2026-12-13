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

In Week 1 you run the finished system. From Week 2, you build one part of it each week. Each part has a **customisation point**: a decision only you can make, such as when a team is needed, which categories are allowed, or what the public can see. By Week 10, your system is different from everyone else's, and you can explain why.

## Ten principles: the course in one table

Each principle is a habit of a responsible developer. Together they help you check a system before you accept it.

| Week | Principle | In one sentence |
|---|---|---|
| 1 | **Clear names and units** | Code is read by people: a name should say what a value means and in what unit. |
| 2 | **Explicit rules** | Name your numbers, cover every case, and test the boundary. |
| 3 | **One record per real thing** | Each thing gets one record and one unique ID; do not store the same fact twice. |
| 4 | **One function, one job** | Return values instead of printing them; test normal, edge and odd cases. |
| 5 | **Never trust input** | Check at the door, explain problems in plain words, change nothing when input is bad. |
| 6 | **Make wrong states hard to reach** | Allow only the moves that make sense; keep the rule next to the data. |
| 7 | **Never lose data** | Save safely, keep a history, and be able to explain what happened. |
| 8 | **Right information for the right person** | Honest numbers; private data kept private. |
| 8 | **Separate what changes from what stays** | Keep decisions (settings, rules) apart from machinery (storage, screens). |
| 8–10 | **Verify before you trust** | Tests, clean runs and code review, especially for code written by AI. |

Weeks 1–6 each have a **⚖️ Good or risky?** exercise: two versions of code that both run. You decide which is better and explain why, using that week's principle and naming who would be harmed.

## The ten weeks

Weeks 1–8 build Campus FoodBridge in `my_foodbridge/`. Start an individual system for a different problem in Week 7. Keep one Final Project notebook and use `my_project/` for your own code and data.

| Week | Topic | Focus | Practical work | Decision or deliverable |
|---|---|---|---|---|
| 1 | [What is an information system?](notebooks/Week_01.ipynb) | values, names, types, f-strings | an offer summary | the system's name |
| 2 | [Rules and decisions](notebooks/Week_02.ipynb) | comparisons, `if`/`elif`/`else`, a first function | `pickup_label`, `urgency` | team size, urgency hours |
| 3 | [Records and data](notebooks/Week_03.ipynb) | lists, dictionaries, `for` loops, totals | `total_portions`, `find_offer` | food categories |
| 4 | [Functions you can trust · Your first files · **Midterm**](notebooks/Week_04.ipynb) | `def`, `return`, docstrings, `assert` tests, creating `.py` files | `rules.py`, `records.py` (`open_portions`) | rule constants in `rules.py` |
| 5 | [Checking input](notebooks/Week_05.ipynb) | string methods, `int()`, exceptions, `try`/`except`, an error list, returning two values | `data_model.py`: `clean_offer` | limits and required fields |
| 6 | [Lifecycles](notebooks/Week_06.ipynb) | dict of lists, `in`, `.get()`, `while` loops, reading a class | `lifecycle.py`: `ALLOWED_MOVES`, `can_move` | whether approval is required |
| 7 | [Files, modules and your first Gradio app](notebooks/Week_07.ipynb) | Files, CRUD and direct imports | Register and save an offer using Gradio | Research 6 and one-page proposal |
| 8 | [Finish FoodBridge and start your project](notebooks/Week_08.ipynb) | Review ideas and integrate the app | Finish FoodBridge, then spend 90 minutes on your system | First working version |
| 9 | [Develop your own system](notebooks/Week_09.ipynb) | Build, review and improve | Demonstrate F1–F8 and test with a partner | Finish the README and rehearse |
| 10 | [Deliver and present](notebooks/Week_10.ipynb) | Verify a clean start | Submit one ZIP by 1:40 | Present from 1:50 to 4:30 |

## How a week works

Each week lasts 270 minutes. From Week 7, keep one Final Project notebook alongside the weekly materials.

In **Weeks 4–6**, every week has the same shape:

| Part | What happens |
|---|---|
| **Class warm-up** | Share your research task in small groups (Weeks 2, 3 and 5–8). |
| **Session 1 · Understand** | One information-systems idea, then four or five Python concepts. Each one is **explained** (what it is, why it exists, how Python runs it, where you meet it in real apps), shown in a short **example** that you **predict** before you run, and practised in a **✍️ Try it**. From the second Try it, you write some of the test cases yourself. You finish with three **🔁 Explain it back** questions. |
| **Session 2 · Practise, then look under the hood** | First you practise: this week's ticket, model it on paper, a short ladder (puzzle → code). Then, together with the instructor, you look **under the hood**: how this week's file works and what happens if something changes, and **⚖️ Good or risky?** |
| **Session 3 · Build and decide** | Write this week's file in `my_foodbridge/`, check it (✅/❌), see your system (`bridge.show`), make **your decision** with evidence from data, and write three lines in your **📓 project journal**. |
| **Finish** | A checklist, **📚 Read more** (a Python Basics section and one chapter of a free book), the research task (if any) and a look at next week. |

In Weeks 7–8 use the prepared practice checks. Week 9 is a three-session development workshop. Week 10 ends with 160 minutes of presentations.

## Research tasks

Six short research tasks (5% each) take the course outside the notebook. In R1 and R2 you look at a real system you know. From Week 4, R3–R6 each teach you one programming concept before you need it, in four moves: **read** (a Python Basics section and one chapter of a free book), **ask** an AI about what stayed unclear, **check** one claim by running a tiny example, and **decide**: give your own view on a question that has no single right answer, such as *"Should a program crash, or keep going with a guess?"* There are no research tasks in Weeks 9–10. See [research tasks](RESEARCH.md).

## Your final project

Choose expenses, tasks, inventory or a problem of your own. A simple working application, manual checks, a clear README and a demonstration can earn 100/100. Optional improvements can earn up to 15 bonus points. [Final project](FINAL_PROJECT.md) · [Notebook](notebooks/Final_Project.ipynb)

## Using AI tools

You may use AI assistants to **explore and to ask questions**, except in the midterm and where a task says otherwise. In research tasks R3–R6 you read first, then ask an AI on purpose about what stayed unclear, and then you check what it said. Whatever you submit, you must be able to explain it: if you submit it, you are responsible for it, whoever wrote it. When an AI helps you, check at least one of its claims yourself and say how you checked. The course grades **understanding and judgement**, not the amount of code.
