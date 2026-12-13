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
| 7 | **Right information for the right person** | Honest numbers; private data kept private. |
| 8 | **Separate what changes from what stays** | Keep decisions (settings, rules) apart from machinery (storage, screens). |
| 8–10 | **Verify before you trust** | Tests, clean runs and code review, especially for code written by AI. |

Weeks 1–6 each have a **⚖️ Good or risky?** exercise: two versions of code that both run. You decide which is better and explain why, using that week's principle and naming who would be harmed.

## The ten weeks

Read this table as a journey that starts with the paper notebook. In Week 1 you meet the finished system that replaces it. In Weeks 2–6 you build its core parts one per week: rules, records, functions, input checks and lifecycles. In Weeks 7–8 you build one small FoodBridge app (`my_app/`) from an empty file, one concept per session, so every line is visible and you see how the same logic sits behind different screens. Weeks 9 and 10 have **no sessions**: each is a single long Final-project class.

| Week | Topic | Python you learn | Part you build | Your decision |
|---|---|---|---|---|
| 1 | [What is an information system?](notebooks/Week_01.ipynb) | values, names, types, f-strings | an offer summary | the system's name |
| 2 | [Rules and decisions](notebooks/Week_02.ipynb) | comparisons, `if`/`elif`/`else`, a first function | `pickup_label`, `urgency` | team size, urgency hours |
| 3 | [Records and data](notebooks/Week_03.ipynb) | lists, dictionaries, `for` loops, totals | `total_portions`, `find_offer` | food categories |
| 4 | [Functions you can trust · Your first files · **Midterm**](notebooks/Week_04.ipynb) | `def`, `return`, docstrings, `assert` tests, creating `.py` files | `rules.py`, `records.py` (`open_portions`) | rule constants in `rules.py` |
| 5 | [Checking input](notebooks/Week_05.ipynb) | string methods, `int()`, exceptions, `try`/`except`, an error list, returning two values | `data_model.py`: `clean_offer` | limits and required fields |
| 6 | [Lifecycles](notebooks/Week_06.ipynb) | dict of lists, `in`, `.get()`, `while` loops, reading a class | `lifecycle.py`: `ALLOWED_MOVES`, `can_move` | whether approval is required |
| 7 | [Your own app: data, files and order](notebooks/Week_07.ipynb) | list of dicts review, files (`open`, `with`, `"w"` vs `"a"`, JSON), `sorted` with a key, slices, counting into a dict | `my_app/logic.py`: rules, saving, sorting, public rows, summary | named constants in `logic.py` |
| 8 | [Modules, menus and a browser screen](notebooks/Week_08.ipynb) | imports, menu loops, callbacks | Finish the public menu and a Gradio button using the same rules. | Choose an interface. |
| 9 | [Review and build studio](notebooks/Week_09.ipynb) *(no sessions)* | Follow one change, then compare two urgency thresholds | choose Track A or Track B, write the **charter**, build studio (**CP1–CP3**) | three decisions for your Final |
| 10 | [Finish, report and Demo day](notebooks/Week_10.ipynb) *(no sessions)* | clean run, `tests.py`, verification log | finish your app, `README.md`, **code freeze**, **Demo day** | — |

By the end of Week 8 you have seen the core design idea of the course: **the logic is the same; only the screen changes.** In Weeks 9–10 you choose **Track A · the kit** (`my_foodbridge/`) or **Track B · your own app** (`my_app/`), finish and test your app, write your report and present it on Demo day.

## How a week works

Weeks 1–8 each have three 90-minute sessions and one notebook.

In **Weeks 4–6**, every week has the same shape:

| Part | What happens |
|---|---|
| **Class warm-up** | Share your research task in small groups (Weeks 2, 3 and 5–8). |
| **Session 1 · Understand** | One information-systems idea, then four or five Python concepts. Each one is **explained** (what it is, why it exists, how Python runs it, where you meet it in real apps), shown in a short **example** that you **predict** before you run, and practised in a **✍️ Try it**. From the second Try it, you write some of the test cases yourself. You finish with three **🔁 Explain it back** questions. |
| **Session 2 · Practise, then look under the hood** | First you practise: this week's ticket, model it on paper, a short ladder (puzzle → code). Then, together with the instructor, you look **under the hood**: how this week's file works and what happens if something changes, and **⚖️ Good or risky?** |
| **Session 3 · Build and decide** | Write this week's file in `my_foodbridge/`, check it (✅/❌), see your system (`bridge.show`), make **your decision** with evidence from data, and write three lines in your **📓 project journal**. |
| **Finish** | A checklist, **📚 Read more** (a Python Basics section and one chapter of a free book), the research task (if any) and a look at next week. |

Weeks 1–3 have a lighter version of this shape, with your code in notebook cells instead of files.

In **Weeks 7–8**, spend 150 minutes on a service queue or repair desk, then 120 minutes applying the same ideas to FoodBridge. Run **Check** for feedback. We provide the practice checks and starter files. Your two original Final tests are separate.

In **Weeks 9–10**, there are **no sessions**: each week is one long class (270 minutes, breaks included) for review, building, finishing your report and Demo day.

**The minimum is always reachable.** If you run every cell and complete the core tasks, you have a working app.

## Research tasks

Six short research tasks (5% each) take the course outside the notebook. In R1 and R2 you look at a real system you know. From Week 4, R3–R6 each teach you one programming concept before you need it, in four moves: **read** (a Python Basics section and one chapter of a free book), **ask** an AI about what stayed unclear, **check** one claim by running a tiny example, and **decide**: give your own view on a question that has no single right answer, such as *"Should a program crash, or keep going with a guess?"* There are no research tasks in Weeks 9–10. See [research tasks](RESEARCH.md).

## Your final project

In the Final you show **one working FoodBridge app that you can explain**, choosing between **two tracks** that show the same six features (**F1–F6**) and use the same marks:

- **Track A · the kit (`my_foodbridge/`):** your Week 4–6 files plus the kit's model files for the rest, your three decisions, and **one extension** from the menu (often choice `"6"`).
- **Track B · your own app (`my_app/`):** your `logic.py` and `tests.py` from Weeks 7–8 behind **your own screen** (**Gradio** by default in Colab or on a PC; **Streamlit** or **tkinter** on your own PC — see [running your app on your own PC](LOCAL_SETUP.md) — or another library with the instructor's OK), with every rule kept in `logic.py`.

How the Final builds across the last four weeks:

- **Weeks 7–8:** build `my_app/` step by step, keep three lines in your 📓 project journal, and meet the two tracks in Week 8, Session 3.
- **Week 9 (one long class):** review Weeks 1–8, choose Track A or Track B, write a half-page **charter**, and work in the **build studio** with three checkpoints (**CP1–CP3**).
- **Week 10 (one long class):** finish your app and a clean run, complete your short **report** (`README.md`), submit one zip at the **code freeze (1:40)**, and present on **Demo day** (3 minutes, a live change, and one question).

See the [final project guide](FINAL_PROJECT.md).

## Using AI tools

You may use AI assistants to **explore and to ask questions**, except in the midterm and where a task says otherwise. In research tasks R3–R6 you read first, then ask an AI on purpose about what stayed unclear, and then you check what it said. Whatever you submit, you must be able to explain it: if you submit it, you are responsible for it, whoever wrote it. When an AI helps you, check at least one of its claims yourself and say how you checked. The course grades **understanding and judgement**, not the amount of code.
