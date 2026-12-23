# FastAPI Project Template — Cloudus Infotech

The standard structure for the Python track. **Every project on this track uses
this layout.** FastAPI does not prescribe one, so we do — otherwise three
freshers produce three different architectures and none of them is reviewable.

This is a working reference, not a skeleton. Read it, run it, then build your
own resource by copying the pattern.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # then edit .env
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs — FastAPI generates that documentation from
your code. You do not write it.

```bash
pytest                           # 9 tests, all should pass
```

## The structure, and why

| Folder | What goes in it | Rule |
|---|---|---|
| `app/main.py` | Entry point, router registration | Keep it thin |
| `app/core/` | Config and security helpers | Nothing here imports from `api/` |
| `app/db/` | Session handling, `Base` | Rarely changes |
| `app/models/` | Database tables | SQLAlchemy only |
| `app/schemas/` | Request and response shapes | Pydantic only |
| `app/api/routes/` | Endpoints, one file per resource | HTTP only, no SQL |
| `app/crud/` | Database operations | No HTTP, no `HTTPException` |
| `tests/` | Tests | One file per resource |

**The rule that matters:** routes handle HTTP, `crud` handles data. A route
should never write a query, and a `crud` function should never raise
`HTTPException`. Keep that line and the code stays testable and reviewable.

**Why models and schemas are separate.** A model is a database table. A schema
is what travels over HTTP. Keeping them apart is what stops a password hash
being returned to a client by accident — look at `UserOut`, which deliberately
has no `hashed_password` field. There is a test for exactly this.

## Things worth reading in the code

- `app/core/security.py` — passwords are hashed, never stored. We use `bcrypt`
  directly; `passlib` is unmaintained and breaks with current bcrypt versions.
- `app/api/deps.py` — how a token becomes a logged-in user
- `app/api/routes/tasks.py` — note that `owner_id` always comes from the token,
  never from the client. Never trust the client.
- `tests/test_tasks.py` — the last test proves one user cannot see another
  user's tasks. That kind of test is worth more than ten happy-path tests.

## Adding your own resource

Same five files every time:

1. `app/models/<thing>.py` — the table
2. `app/schemas/<thing>.py` — Create, Update, Out
3. `app/crud/<thing>.py` — the database operations
4. `app/api/routes/<thing>.py` — the endpoints
5. `tests/test_<thing>.py` — the tests

Then register the router in `main.py`. That is the whole pattern.

## Notes

- `Base.metadata.create_all` in `main.py` is fine for training. On a real
  project use Alembic migrations — you will cover this in Week 11.
- `.env` is gitignored. It must never be committed, and never pasted into an
  AI tool. See the AI rules sheet.
