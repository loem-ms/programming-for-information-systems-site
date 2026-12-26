# Assessment

The course assesses what you **understand, build, test and explain**. The weights below are the **proposed plan**; the instructor will confirm them with the university before assessment begins. Calendar deadlines and file names are announced in class.

| Component | Weight | What counts |
|---|---:|---|
| Participation | 10% | Taking part in class activities and the weekly reflection form |
| Six research tasks | 30% | 5% each: what you read or found, a concrete example, a check, and your own reasoning |
| Individual midterm (Week 4) | 30% | Reading, writing and testing code; judging AI code; explaining a decision |
| Final project (Weeks 7–10) | 30% | Individual app (50), report (40) and presentation (10) |
| **Total** | **100%** | |

**Submit** by email to [submit.progmis@gmail.com](mailto:submit.progmis@gmail.com), unless the instructor announces another route. Keep your own copy of everything you submit.

Read this page at the start of the course, and again before the midterm and the final project. The sections below follow the order of the course itself: taking part each week, the research tasks, the midterm, and then the final project.

## Participation (10%)

Join the Session 1–3 activities: predictions, pair work, Good-or-risky discussions and class warm-ups. After each week, fill in the [weekly reflection form](COURSE_LINKS.md). A missing form is followed up; it is not an automatic absence.

## Research tasks (30%)

Six short tasks, 5% each. R1 and R2 connect a week's idea to a real system. R3–R6 each teach you one programming concept in five steps: read and organise, ask an AI about what stayed unclear, compare and check, your view, sources and honesty. See [research tasks](RESEARCH.md) for the topics, the steps and the schedule.

**R1 and R2**

| Criterion | Points |
|---|---:|
| A relevant example and at least one named source | 1 |
| An accurate explanation in your own words | 1 |
| A concrete case (for example, an edge case or a real field) | 1 |
| Your reasoning, including one limit or open question | 1 |
| Clear evidence, including how you checked any AI answer | 1 |
| **Total** | **5** |

**R3–R6**

| Criterion | Points |
|---|---:|
| **Read and organise:** a summary in your own words (5–8 sentences: what it is, why it exists, how it works, one common mistake) and a tiny example you ran, with its output | 1 |
| **Ask an AI:** 6–10 key lines of the conversation, including your two follow-up questions (an everyday example from Cambodia, and "What can go wrong?"). No AI access: the same with a classmate or the instructor, or your questions answered from a second book chapter | 1 |
| **Compare and check:** one place where the book and the AI agree in different words, differ, or where the AI was vague or wrong; one claim tested by running a tiny example | 1 |
| **Your view:** a clear side on the debate question in 150–250 words, with a reason from the course's case | 1 |
| **Sources and honesty:** the sections and chapters you read and the AI tool you used are named; invented examples only, no real personal data | 1 |
| **Total** | **5** |

For R1 and R2, AI tools are allowed but not needed. If you use one, check at least one claim yourself and say how you checked. Students who do not use AI can earn the same full marks. For R3–R6, you read first; the AI conversation comes after the reading and is part of the task, and comparing and checking it is part of the mark. Your summary and your view must be your own words.

## Midterm (30%)

After the weekly participation and research tasks, the midterm is the first component you complete entirely on your own.

**When:** Week 4, Session 3 (**60 minutes** individual exam + **30 minutes** setup, submission & live debrief). **Access:** [Midterm page](MIDTERM.md) (PIN code shared in class). **Individual work.** Allowed: your own notes, the weekly notebooks and the Python Basics notebook. **Not allowed:** AI tools, messaging or sharing code.

The midterm tests **understanding** of Weeks 1–4 in a new everyday setting (**Campus Library Desk**), not memory.

| Part | Task | Points |
|---|---|---:|
| 1 | Read & trace code by hand (types, loop trace, `print` vs `return`, records) | 24 |
| 2 | Turn a flowchart into a rule function (`loan_action`) + explain a policy change | 24 |
| 3 | Work with records: `desk_summary(loans)` returns a summary dictionary | 28 |
| 4 | Audit, test & repair AI-written code (`most_overdue_id`) + harm report | 24 |
| End | **My key line** (mandatory ownership check) + clean run | required |

After you submit, a short **2–3 minute oral check**: the instructor asks about your **My key line** and one other line or test from your notebook. If you cannot explain your own code, the marks for that part can be reduced.

## Final project (30%)

Weeks 1–8 build Campus FoodBridge in `my_foodbridge/`. Start an individual system for a different problem in Week 7. Keep one Final Project notebook and use `final_project/` for your own code and data. [Final project](FINAL_PROJECT.md)

### Proposed assessment · 100 base points

| Area | Points | Evidence for full credit |
|---|---:|---|
| F1 Create | 5 | Add a valid row with a unique ID. |
| F2 Read | 5 | List saved records with clear labels. |
| F3 Update | 5 | Change only the selected record. Keep its ID. |
| F4 Delete or cancel | 5 | Remove or cancel the chosen row. Explain its effect on the report. |
| F5 Persistence | 5 | Reopen the saved records after restarting. |
| F6 Validation | 5 | Explain a rejected input and preserve the data. |
| F7 Business rule | 5 | Apply one rule to valid data and show its effect. |
| F8 Reporting | 7 | Calculate one correct measure with units and explain a decision. |
| Python | 5 | Use readable names and reusable functions. Keep rules separate from controls. |
| Usability | 3 | A user can complete the main task and see the result. |
| Report: motivation and problem | 8 | Say who the user is, what goes wrong now and what they must decide. |
| Report: design | 8 | Explain the screen, the path from a click to a saved record and one choice. |
| Report: information | 8 | Say what one record holds, why each value is needed and what is left out. |
| Report: discussion | 16 | Argue with evidence from tests whether the problem is solved. Name what is missing. |
| Presentation and understanding | 10 | Show slides and the running app, and answer a question about the code. |

The app is worth **50 points**, the report **40** and the presentation **10**. Each area earns credit separately. You can earn **100/100** with the starter, a simple text menu or Gradio. Manual verification is enough. Charts, databases, AI services, extensions and automated tests are optional.

### Optional bonus · up to 15 points

| Improvement beyond the basics | Maximum |
|---|---:|
| Useful extra functionality such as export or undo | 4 |
| Further reporting such as a comparison over time | 3 |
| User support such as Khmer labels or accessibility | 3 |
| Technical improvement such as useful automated tests or recovery | 3 |
| Original solution to a specific user problem | 2 |

Demonstrate and explain each improvement. Count it once. Basic and bonus scores are recorded separately. The proposed calculation adds bonus to the base and applies the university's grade cap. At a cap of 100, 85 + 5 gives 90 and 100 + 12 stays 100 with 12 bonus recorded.

## Fairness and integrity

The same fairness rules apply to every component above.

- Your submitted work must be your own, and you must be able to explain it.
- Share ideas and help classmates understand; do not share complete answers to assessed tasks.
- If illness or an emergency affects a deadline, email the instructor as early as you can.
