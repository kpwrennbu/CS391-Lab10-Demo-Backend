# FastAPI + pytest Testing Demo

A small FastAPI app with a few endpoints and a pytest suite that shows fixtures, parametrization, and request testing with `TestClient`.

## What you'll show in class (10–15 minutes)
1) **Create & activate a virtual env** (or use conda)
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2) **Run the API** (optional)
   ```bash
   uvicorn app.main:app --reload
   ```
   Visit http://127.0.0.1:8000/health

3) **Run tests**
   ```bash
   pytest -q
   ```
   - Point out: fixtures, parametrized tests, and how invalid input is handled.

## Student walkthrough

### 1) Project layout
```
app/main.py              # FastAPI app with in-memory "db"
tests/test_health.py     # basic smoke test
tests/test_items.py      # CRUD and validation tests
```

### 2) Run tests
```bash
# From project root (recommended)
source .venv/bin/activate   # if using the local venv
pytest -q

# If you don't activate the venv, you can run the venv's pytest directly:
.venv/bin/pytest -q

# NOTE: To make imports robust when running tests from different locations,
# this project includes `tests/conftest.py` which ensures the project root
# is added to Python's import path during test collection. You shouldn't need
# to set PYTHONPATH manually.
```

### Tests explained

Quick overview of the test files and what they show:

- `tests/test_health.py` — a simple smoke test that checks the `/health` endpoint
   returns `{"status": "ok"}`. Useful to demonstrate a minimal request.
- `tests/test_items.py` — the core suite for the CRUD API. It covers:
- `tests/test_items.py` — the core suite for the CRUD API. It covers:

   - creating, reading, updating, and deleting items

   - handling duplicate-create conflicts (409)

   - pydantic validation errors (422 for invalid payloads)

   - parametrized tests to exercise multiple values

   - an `autouse` fixture called `clean_db` which resets the in-memory `DB`

      before and after each test so tests run in isolation.
- `tests/conftest.py` — a test helper that ensures the project root is added to
   `sys.path` so `from app.main import ...` works consistently during collection.

Running or focusing tests:

```bash
# run a single test file
.venv/bin/pytest tests/test_items.py -q

# run a single test by node id (file::function)
.venv/bin/pytest tests/test_items.py::test_create_and_read_item -q
```

These commands are safe to run from the project root. If you activated the
venv, you can omit the `.venv/bin/` prefix and use `pytest` directly.

Detailed breakdown of each test in `tests/test_items.py`:

- `test_create_and_read_item()`

   - Purpose: verify a POST creates an item and a subsequent GET returns exactly
      the same data.
   - Steps:
      1. POST to `/items/1` with payload `{name: kettlebell, quantity: 3}`.
      2. Assert response status is 201 and returned JSON contains `id`,
          `name` and `quantity` matching the payload.
      3. GET `/items/1` and assert status 200 and JSON equals the previously
          returned object.

- `test_duplicate_create_conflict()`

   - Purpose: ensure creating the same item id twice returns a 409 conflict.
   - Steps:
      1. POST `/items/2` with a valid payload — expect 201.
      2. POST `/items/2` again with the same payload — expect 409.

- `test_update_item_parametrized(qty)`

   - Purpose: test updating an existing item with several quantities using
      parametrization.
   - Steps:
      1. POST `/items/5` to create the item.
      2. PUT `/items/5` with a new `quantity` (parametrized over [0,5,10]).
      3. Assert response status 200 and returned `quantity` equals the
          parametrized `qty`.

- `test_validation_error_negative_quantity()`

   - Purpose: assert that Pydantic validation rejects invalid input (negative
      quantity) and returns 422.
   - Steps: POST `/items/7` with `quantity: -1` and assert status 422.

- `test_delete_and_404()`

   - Purpose: verify delete behavior and that a deleted item becomes 404.
   - Steps:
      1. POST `/items/9` to create an item.
      2. DELETE `/items/9` and expect 204.
      3. GET `/items/9` and expect 404.

Notes:

- The `clean_db` fixture (autouse) clears the `DB` before and after each test
   which ensures tests are independent and can run in any order.


### 3) Extend
- Add new fields (e.g., price), write failing test, implement, re-run.

## Teaching notes
- Keep persistence in-memory to focus on testing, not databases.
- Show how to isolate state per test using a fixture that resets the store.
- Demonstrate 422 (validation) vs 404 (not found).

