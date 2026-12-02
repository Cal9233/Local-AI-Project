# Code Rules: Dos and Don'ts

Short, practical rules for writing code in this project. Sections 1–9 come from this
project and say where you ran into each rule; sections 10–17 are general Python rules that
apply to any code you write. The project-level layout (layers, tests, dependencies) is in
`docs/ENGINEERING_CONVENTIONS.md`; this file is the everyday checklist.

Last updated: 2026-12-01

## 1. Functions and types

| Do | Don't | Why |
|---|---|---|
| Put type hints on every function: `def read_pdf_pages(path: Path) -> list[tuple[int, str]]:` | Leave the contract unwritten | Hints document what goes in and out, and your editor warns you before you run anything |
| Write `name: type` — the parameter name first, then its type | Write `def example(str):` | That makes a parameter *named* `str` and hides the built-in `str` inside the function |
| Give public functions a docstring: what it does, args, returns, raises | Explain the function only in chat | The docstring is what `help()` and Cmd+hover show you and the next reader |
| Return values from rules functions; keep `print()`/`input()` in the interface | Print from inside a rules function | Functions that return values can be unit-tested (lesson 1.2) |
| Name variables for what they hold (`csv_path`, `email_path`) | Reuse a vague name (`file_path` for a folder) | Lesson 1.2: a folder path went where the CSV path belonged |

**Type hints are not enforced by Python.** `read_pdf_pages(42)` still runs and fails inside.
Some libraries do enforce them: Pydantic (`quantity: int` in `Quote`) and FastAPI
(`requested_quantity: int` in an endpoint).

## 2. Checking data: boundaries, not everywhere

| Do | Don't | Why |
|---|---|---|
| Check types and values where data enters from outside | Add `isinstance` checks to every function | Inside your own code, data has already been checked once; checking again adds clutter, not safety |
| Convert types once, at load (`int`, `Decimal`) | Compare raw strings | `"10" >= "9"` is `False` and raises nothing (lesson 1.7) |
| Raise an exception for invalid input (`ValueError`) | Return `False`, `-1` or an error string | The caller can't miss an exception (lesson 1.4) |
| Fail loudly with a message that says what to fix | Let a missing setting become `None` and crash later | Lesson 4.3 setup: a missing `.env.mac` gave `MODEL=None` and a confusing error |

The boundaries in this project:

| Boundary | Checked by |
|---|---|
| Model output | Pydantic schema, then compared with the source text |
| HTTP requests | FastAPI parameter types |
| User input / CSV values | `find_eligible` validation; types converted in `load_quotes` |
| Env files | `require_local_settings()` in `config.py` |
| PDF and email files | the reader functions (missing file, wrong format, empty page) |

## 3. Money and numbers

| Do | Don't | Why |
|---|---|---|
| Use `Decimal("2150.00")` from the original string | Use `float` | Floats can't store most decimal prices exactly |
| Store money in SQL as integer cents | Store prices as REAL | Same reason, in the database |
| Do arithmetic (unit price from a total) in Python | Let the model divide or add | Lesson 2.4: the model computed `unit_price` even when told to copy values only |
| Test every comparison with both sides equal | Test only clearly-above and clearly-below | Lesson 1.6: `>=` → `>` failed only T02/T03, the equal-stock cases |

## 4. Files and paths

| Do | Don't | Why |
|---|---|---|
| Build paths from the file's location: `Path(__file__).resolve().parent` | Rely on the folder you ran Python from | The script works from any folder (lesson 1.2) |
| Read a plain-text file with `.read_text()` (one string) | Use `csv.reader` on something that isn't a CSV | Lesson 2.4: a CSV reader would split `9,850.00` at the comma |
| Open PDFs with `pypdf` | Call `.read_text()` on a PDF | Lesson 4.3: `UnicodeDecodeError` — PDF text is compressed inside the file |
| Store page numbers starting at 1 | Store Python's 0-based index | The number is for a person opening the PDF |
| Run project code as a module: `python -m quote_assistant.model` | Run `python quote_assistant/model.py` | `from quote_assistant...` imports only resolve from the project root |

## 5. Errors and exceptions

| Do | Don't | Why |
|---|---|---|
| Catch the specific exception you expect (`ConnectionError`, `httpx.TimeoutException`) | Use bare `except:` or `except Exception:` | A broad catch hides bugs you didn't plan for |
| Keep each `try` small, around the line that can fail | Wrap many steps in one `try` | An `except` only catches errors from its own `try`; separate blocks keep a server error from being reported as a schema error (lesson 2.4) |
| Let the function that finds a problem raise it; let the caller decide | Catch your own `raise` in the same function | Lesson 1.4: the caller never saw the error |
| Exit with code 1 when the program failed | Print "failed" and exit 0 | Scripts and CI read the exit code, not the message (lesson 2.3) |

## 6. Working with models

| Do | Don't | Why |
|---|---|---|
| Put instructions in the system message and the document in the user message | Glue them into one string | Instructions stay fixed and versioned; supplier text stays data (lesson 2.4) |
| Version prompts (`SYSTEM_PROMPT_V1`, `V2`) and record which produced a result | Edit a prompt in place without noting it | You can't explain a change you can't trace |
| Change one thing per experiment, run it several times, record model and settings | Change prompt and temperature together | Otherwise you can't say what caused the difference |
| Use prompt rules and the schema for correctness; temperature for consistency | Expect temperature 0 to make answers right | Temperature 0 repeats the most likely answer, right or wrong (2.4 checkpoint) |
| Check extracted values against the source | Trust output because it validated | Valid ≠ correct: invented `warranty`, "per unit", SV for "Inspected/Tested" (lessons 2.2, 2.4) |
| Confirm an instruction was actually sent (`print(chat)`) before judging the model | Assume the code sent what you meant | Lesson 2.4: `from_history` silently dropped the system prompt |
| Treat supplier documents as untrusted data | Follow instructions found inside them | A document can contain text that looks like instructions |

## 7. Libraries and docs

| Do | Don't | Why |
|---|---|---|
| Read the source when docs are thin: `help(lms.Chat)`, Cmd+click, `print(lmstudio.__file__)` | Guess at a function's arguments | Installed libraries live in `.venv/lib/python3.12/site-packages/` |
| Pin new packages in `requirements.txt` with `==` | Install without recording it | Another machine can't reproduce your setup otherwise |
| Treat an unused variable or import as a warning sign | Ignore it | Lesson 2.3: an unused `Client` meant the timeout was never applied |

## 8. Config and secrets

| Do | Don't | Why |
|---|---|---|
| Keep hosts, model names and keys in `.env.mac` / `.env.linux` | Write them into code | One codebase runs on both machines |
| Choose behaviour from settings (`MODEL_PROVIDER`) | Branch on the operating system (`if OS_NAME == "Darwin"`) | The OS and the model server are separate choices |
| Keep real env files git-ignored; commit `.env.example` | Commit a file that holds an API key | Anything pushed to GitHub should be treated as public |

## 9. Git

| Do | Don't | Why |
|---|---|---|
| Branch per lesson or feature; merge through a pull request | Commit straight to `main` | `main` stays working |
| Write commit messages that say what changed and why | "fix stuff" | Your future self reads the history |
| Run the tests before committing | Commit and hope | `python -m pytest -q` takes under a second |

---

# General Python rules

## 10. Naming and style

| Do | Don't | Why |
|---|---|---|
| `snake_case` for variables and functions, `PascalCase` for classes, `UPPER_CASE` for constants | Mix styles (`partNumber`, `Max_Attempts`) | Python readers rely on the shape of a name to know what it is (PEP 8) |
| Use names that say what the value is: `eligible_quotes`, `unit_price` | Use `data`, `x`, `temp`, `thing` outside tiny loops | You read code far more often than you write it |
| Avoid built-in names: `list`, `dict`, `str`, `id`, `type`, `input`, `sum`, `max` | Name a variable `list = [...]` | It hides the built-in; the next `list(...)` call breaks with a confusing error |
| Put repeated numbers in named constants (`MAX_ATTEMPTS = 3`) | Scatter "magic numbers" (`if attempt > 3`) | One place to change, and the name explains the meaning |
| Mark private helpers with a leading underscore (`_normalize`) | Expose every helper as public | Tells readers which functions are the module's real interface |

## 11. Python gotchas

| Do | Don't | Why |
|---|---|---|
| Use `None` as a default and create the list inside: `def f(items=None): items = items or []` | Use a mutable default: `def f(items=[])` | The same list is shared between every call and keeps growing |
| Compare with `None` using `is None` / `is not None` | Write `== None` | `is` checks identity; `==` can be overridden and give surprising results |
| Use `==` to compare values | Use `is` to compare numbers or strings | `is` checks whether two names point to the same object, not equal values |
| Write `if value is None:` when 0 or an empty string is a valid value | Write `if not value:` for "missing" | `not 0`, `not ""` and `not Decimal("0")` are all `True`; a real zero looks missing |
| Build a new list when filtering: `[q for q in quotes if ...]` | Remove items from a list while looping over it | Elements get skipped silently |
| Know `/` always returns a float and `//` floors | Use `/` on money or counts and expect an int | `7 / 2` is `3.5`; with money, use `Decimal` anyway |
| Copy a list or dict when you need an independent one (`list(x)`, `dict(x)`, `copy.deepcopy`) | Assume `b = a` makes a copy | Both names point to the same object; changing `b` changes `a` |

## 12. Functions

| Do | Don't | Why |
|---|---|---|
| Make each function do one job | Write a function that loads, filters, prints and saves | Small functions are easy to name, test and reuse |
| Return early for special cases (`if not rows: return []`) | Nest `if` blocks four levels deep | Flat code is easier to follow |
| Pass data in as arguments and return results | Read or change global variables inside a function | Hidden inputs make functions hard to test and reason about |
| Use keyword arguments for calls with several parameters: `store_extracted(conn, q, source_file=..., record_no=...)` | Pass six positional values in a row | Names prevent swapped arguments |
| Use `*` to make later parameters keyword-only when order is easy to confuse | Rely on callers remembering the order | Python then rejects positional calls for those parameters |

## 13. Data structures

| Do | Don't | Why |
|---|---|---|
| Use a `dataclass` or Pydantic model for a record with fixed fields | Pass loose dicts with string keys everywhere | Typos in a dict key fail late (`KeyError`); attributes fail early and autocomplete |
| Use `dict.get(key)` when a key may be missing, and `dict[key]` when it must exist | Use `.get()` everywhere | `.get()` hides a missing required key as `None` |
| Use `enumerate(items, start=1)` for numbered loops | Keep a manual counter (`i = i + 1`) | Fewer lines, no off-by-one |
| Use `zip(a, b)` to walk two lists together | Index both with `range(len(a))` | Clearer, and stops at the shorter list |
| Use a comprehension for a simple transform or filter | Write a comprehension with nested loops and conditions | Past one `for` and one `if`, a normal loop reads better |
| Use a `set` for "have I seen this?" checks | Search a list with `in` inside a loop | Set lookups are fast; list lookups get slower as the list grows |

## 14. Files and resources

| Do | Don't | Why |
|---|---|---|
| Open files with `with open(path, encoding="utf-8") as f:` | Call `open()` without `with` | `with` closes the file even if an error happens |
| Pass `encoding="utf-8"` when reading or writing text | Rely on the system default encoding | Defaults differ between Mac, Linux and Windows |
| Use `pathlib.Path` (`/` to join, `.exists()`, `.suffix`) | Build paths by gluing strings with `"/"` | Paths stay correct across operating systems |
| Use `with sqlite3.connect(...)` or close connections explicitly | Leave connections open | Open connections can lock the database file |

## 15. Imports and modules

| Do | Don't | Why |
|---|---|---|
| Put imports at the top, grouped: standard library, third-party, then project | Scatter imports through the file | Readers see all dependencies at once (exception: an optional SDK imported inside the function that needs it) |
| Import names explicitly: `from decimal import Decimal` | Use `from module import *` | You can't tell where a name came from, and names can collide |
| Guard script code with `if __name__ == "__main__":` | Run side effects at import time | Importing a module for tests shouldn't start a model call (lesson 1.2) |
| Delete unused imports and dead code | Leave commented-out code in the file | Git keeps the history; leftovers mislead readers |

## 16. Output, logging and comments

| Do | Don't | Why |
|---|---|---|
| Use f-strings: `f"Attempt {attempt}/{MAX_ATTEMPTS}"` | Use `+` with `str()` or `%` formatting | Easier to read, fewer type errors |
| Use `logging` in library code; keep `print` for the command-line interface | `print` debug messages from library functions | Logging can be turned up, down or off without editing code |
| Write comments that explain **why** | Write comments that repeat **what** the code says | `# ollama raises ValidationError on a wrong route` helps; `# add 1` doesn't |
| Remove debug prints before committing | Commit `print("HERE")` | Noise in the output hides real messages |

## 17. Safety

| Do | Don't | Why |
|---|---|---|
| Use parameterized SQL: `conn.execute("... WHERE part_number = ?", (pn,))` | Build SQL with f-strings or `+` | Text in the value can change the query (SQL injection) |
| Treat file contents, HTTP input and model output as untrusted | Pass them to `eval`, `exec` or a shell command | They can contain code or commands |
| Keep secrets in environment variables | Print or log API keys | Logs get shared and stored |

