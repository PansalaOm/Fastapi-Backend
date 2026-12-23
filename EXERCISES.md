# Python Track (FastAPI) — Weeks 9 to 14

Task specs for the Python track. One task per week. Give it Monday morning; it
is the week's work.

The project across all six weeks is a **Service Desk** — customers raise
tickets, staff handle them. You build it up week by week, then Weeks 15–16 you
build something different from an empty folder.

**The rule that applies to every week:** everything goes through a branch and a
pull request. Every line you submit, you explain. If an AI tool wrote it and
you cannot walk through it, it does not count and it goes back.

**A note on this track.** FastAPI's own documentation is unusually good and is
the backbone of these six weeks. Hindi video material for FastAPI is thin, so
you will be reading English documentation most days. That is a skill worth
having anyway.

You are given a **project template** in Week 9 with a working `Task` resource,
auth and tests. Read it, run it, then copy the pattern. Do not modify the
`Task` resource — it is your reference when you are stuck.

---

## Week 9 — Python fundamentals

**Learn first**
- Real Python: "Python 3 Basics" article series, sections on data structures
  and functions (~3 hrs)
- Real Python: "Object-Oriented Programming in Python" (~1.5 hrs)
- Real Python: "Python Type Checking" (~1 hr)

You already know JavaScript. Most of this is the same ideas in different
syntax. Spend your time on what is genuinely different: indentation as
structure, dictionaries, list comprehensions, and type hints. **Type hints
matter more on this track than on any other** — FastAPI reads them to build
validation and documentation, so they are not decoration.

**Then build**

Python exercises run from the command line. No framework, no web server.

1. A `Ticket` class with subject, priority, status and created date. A
   constructor, and a method returning a one-line summary. Type-hint everything.
2. An `Agent` class. A ticket can be assigned to an agent. Model that
   relationship in plain Python objects.
3. An abstract `Notification` base class with `EmailNotification` and
   `SmsNotification` children, each implementing `send()` differently. Call both
   through the base type.
4. Given a list of 20 ticket objects: count open tickets, group them by
   priority into a dictionary, and sort by created date. Use list
   comprehensions where they are clearer than a loop, and say in a comment
   where they are not.
5. Set up a virtual environment, install `mypy`, and get your code passing
   `mypy` with no errors.

**Done when**
- All five exercises run without errors
- `mypy` passes cleanly on your code
- The virtual environment works and `requirements.txt` is committed —
  `.venv/` is not
- Written answer: what does a type hint actually do at runtime in Python, and
  why does FastAPI care about them so much?

**Check yourself**
What is the difference between a list and a tuple, and when would you
deliberately choose the tuple?

**Trainer note**
Freshers who did the JavaScript weeks well move fast here. If someone struggles
in Week 9, it is usually not Python — it is that the OOP concepts never landed.
Worth catching now rather than at Week 12.

---

## Week 10 — FastAPI basics

**Learn first**
- FastAPI official Tutorial — User Guide, from "First Steps" through to
  "Handling Errors" (~3 hrs). Work through it, do not just read it.

**Then build**

Set up the template, read it, then build the Service Desk API. No database yet
— hold tickets in a list in memory.

1. Clone the project template, run it, and get its 9 tests passing.
2. Read `app/api/routes/tasks.py` and `app/crud/task.py`. Write two sentences
   on why the database operations live in a separate file from the routes.
3. Build ticket endpoints following the same pattern: list, get one, create,
   update, delete.
4. Pydantic schemas for each: `TicketCreate`, `TicketUpdate`, `TicketOut`.
5. Validation through Pydantic: subject must not be empty, priority must be one
   of three values, and the error message must be useful.
6. Correct status codes throughout — 200, 201, 204, 400, 404, 422.
7. Filtering on the list endpoint via query parameters.
8. Open `/docs` and use every endpoint from there.

**Done when**
- `/docs` shows every endpoint with correct request and response shapes
- Sending nonsense to any endpoint returns a clean 422 explaining what was
  wrong, never a stack trace
- No route function contains data-handling logic — it is all in `crud`
- Written answer: what does `response_model` actually do, and what happens if
  the object you return has extra fields?

**Check yourself**
Where did the `/docs` page come from? You did not write it — what generated it,
and from what?

**Trainer note**
Point 2 is the one that matters. If a fresher cannot articulate the
routes-versus-crud split by the end of this week, everything after gets messy.

---

## Week 11 — Database, SQLAlchemy and migrations

**Learn first**
- SQLAlchemy 2.0 ORM Quick Start (~1.5 hrs)
- FastAPI Tutorial: SQL Databases (~1 hr)
- Alembic tutorial (~1 hr)

You spent Weeks 6 and 7 on SQL. This week connects that to real code. The ORM
writes the queries, but you must still know what it is doing — if you cannot
predict the SQL, you cannot fix it when it is slow.

**Then build**

1. Models for `User`, `Ticket` and `Comment`:
   - A ticket belongs to a customer and optionally an assigned agent
   - A ticket has many comments
   Relationships defined both ways.
2. Alembic set up, and your first migration generated and applied. Do not use
   `create_all` — that is only in the template for convenience.
3. A seed script creating 5 users and 30 tickets with comments.
4. Replace the in-memory list — the API now reads and writes the database.
5. The list endpoint returns the comment count per ticket **without** the N+1
   problem. Turn on SQLAlchemy `echo=True` and prove it: the query count before
   and after, committed as a note.
6. Filtering, sorting and pagination on the list endpoint, with a maximum page
   size.

**Done when**
- Dropping the database, running `alembic upgrade head` and seeding gives a
  working app from empty
- The query-count evidence for point 5 is committed
- No endpoint can return unbounded rows
- Written answer: what is the N+1 problem, how did you spot it, and how did you
  fix it?

**Check yourself**
Look at the SQL that SQLAlchemy generates for your list query. Could you have
written it yourself? If not, go back to your Week 6 notes.

**Trainer note**
The N+1 exercise is the most valuable thing in this week. Seeing the query
count drop from 31 to 2 teaches something most juniors never learn. Do not let
them skip the evidence.

---

## Week 12 — Auth and authorisation

**Learn first**
- FastAPI Tutorial: Security — the whole section, through to "OAuth2 with
  Password and JWT" (~2.5 hrs)
- FastAPI: Dependencies, including sub-dependencies (~1 hr)

**Then build**

The template already has working registration and login. Extend it.

1. Add a `role` to `User` — `customer`, `agent` or `admin`.
2. A `get_current_agent` dependency returning 403 for anyone else.
3. Authorisation rules enforced on the server:
   - Customers see only their own tickets
   - Agents see all, and can assign and change status
   - Only admins can delete
4. Internal comments: agents can mark a comment internal. A customer must never
   receive it — check the JSON response body, not just what a UI would show.
5. A change-password endpoint requiring the current password.
6. Tests proving a customer cannot reach an agent-only endpoint, and cannot
   fetch another customer's ticket.

**Done when**
- A customer calling the API with another customer's ticket id gets 403, tested
  in `/docs` or Postman
- The internal comment is absent from the customer's JSON response entirely
- No password or token appears in any log output
- `UserOut` still has no password field — verify with a test
- Written answer: why 401 for a missing or bad token, but 403 for a valid token
  without permission?

**Check yourself**
Your `get_current_user` dependency runs on every protected endpoint. What
happens if it raises an exception — where does that error go, and what does the
client see?

**Trainer note**
Point 4 is the security lesson. Show them the raw JSON response in `/docs`. If
the internal comment is in the response body, it was never hidden — filtering
it in a UI later would not have helped.

**Month 3 check runs at the end of this week.**

---

## Week 13 — Async, background tasks and testing

**Learn first**
- FastAPI: Concurrency and async/await — the explanation page (~45 min)
- FastAPI: Background Tasks (~30 min)
- FastAPI: Testing, and pytest fixtures (~1.5 hrs)

**Then build**

1. Convert the ticket endpoints to `async def`. In your pull request, explain
   what actually changed and what did not — this matters more than the change
   itself.
2. A background task writing to a log file whenever a ticket status changes.
3. Tests covering every endpoint, following the pattern in
   `tests/test_tasks.py`.
4. Tests for the failure paths, not only the happy ones: bad input, missing
   auth, wrong role, not found.
5. Test coverage above 80% on your own code. Install `pytest-cov` and commit
   the report.

**Done when**
- `pytest` passes with everything green
- Coverage is above 80%, with the report committed
- At least half your tests check a failure case
- Written answer: when does `async` genuinely help here, and when is it
  pointless? Name a specific endpoint of each kind.

**Check yourself**
If you put a slow blocking call inside an `async def` endpoint, what happens to
every other request? Why?

**Trainer note**
Point 1 is a trap worth setting. Many freshers assume `async` makes things
faster automatically. A fresher who correctly says "nothing got faster, because
my database calls are still synchronous" has understood something real.

---

## Week 14 — Structure, logging and deployment

**Learn first**
- FastAPI: Bigger Applications — Multiple Files (~45 min)
- Python logging HOWTO (~45 min)
- Any current FastAPI deployment guide (~30 min)

**Then build**

1. Review your structure against the template. Anything that drifted, fix.
   Routes handle HTTP; `crud` handles data; no `HTTPException` in `crud`.
2. Proper logging: every request, and every error with its stack trace. Not
   `print()`.
3. Settings tidied: everything from `.env`, one `.env.example` committed,
   nothing secret in the repository.
4. A `Dockerfile` that builds and runs.
5. Deploy it somewhere reachable. Put the URL in the README.
6. A README a new developer could follow tomorrow.

**Done when**
- The app runs on a public URL and `/docs` works there
- `.env` is not in the repository — check the Git history, not just the current
  files
- Logs are written to a file, not only the console
- Written answer: if this broke at 2am, what in your logs would tell you why?

**Check yourself**
Which of your tests would still pass if you deleted your authorisation
dependencies? If the answer is "most of them", your tests are not testing what
you think.

**Trainer note**
The `.env` history check catches a real and common mistake. `git log --all -- .env`
finds it. A fresher who committed it early and only later added the gitignore
still has the secret in history — better they discover that here than on a
client project.

---

## Scoring across the six weeks

Same five categories as every other week. Things worth particular attention on
this track:

| Signal | What it tells you |
|---|---|
| Cannot explain the routes-versus-crud split by Week 10 | Everything after will get messy — address it immediately |
| Type hints missing or wrong | Has not understood why FastAPI works the way it does |
| The N+1 exercise in Week 11 | Whether they can diagnose, not just build |
| The JSON response check in Week 12 | Whether they think about security at all |
| The async answer in Week 13 | Whether they understand or are repeating a slogan |
| Tests in Week 14 | Whether they test failure paths or only the happy path |

**A note on allocation.** This track requires reading English documentation
daily and assembling structure that other frameworks hand you. It suits a
stronger, more independent candidate. If your Python fresher is struggling in
Week 10, the problem is usually the reading load, not the code — check that
first before assuming a technical gap.
