# Commands

Commands for working on this project. Run all of them from the project folder unless a note says otherwise.

Last updated: 2026-12-01

## 1. Getting started (machine and project folder)

This project has no dev container yet: there is no `.devcontainer/` folder, and Docker only comes in at Milestone 9. For now, "booting up" means opening a terminal, going to the project folder and turning on the venv (section 2).

| Step | Command | Notes |
| --- | --- | --- |
| Go to the project | `cd ~/Local-AI-Project` | |
| Get the latest changes | `git pull` | Then reinstall packages (section 2) |
| Connect to the Ubuntu GPU workstation | `ssh <user>@<workstation-host>` | Not set up yet: fill in the user and host |
| Check that Docker is installed | `docker --version` | Milestone 9 only. Docker is installed outside the venv |

## 2. Virtual environment and packages (uv)

The packages are listed in `requirements.txt` and installed into `.venv`, which uses Python 3.12. Your system `python3` may be a different version, so turn on the venv first.

| Task | Command | Notes |
| --- | --- | --- |
| Create the venv (first time only) | `uv venv --python 3.12` | Creates `.venv/` |
| Turn on the venv | `source .venv/bin/activate` | Your prompt then shows `(.venv)` |
| Turn off the venv | `deactivate` | |
| Install or update packages | `uv pip install -r requirements.txt` | Re-run after every `git pull` |
| Add a new package | `uv pip install <package>` | Then add `<package>==<version>` to `requirements.txt` |
| List installed packages | `uv pip list` | |
| Check which Python is running | `which python` and `python --version` | Should be `.venv/bin/python`, version 3.12 |
| Check that a package imports | `python -c "import pydantic; print(pydantic.VERSION)"` | |

## 3. Running project files

| Task | Command | Notes |
| --- | --- | --- |
| Run the quote search (CLI) | `python -m quote_assistant.main` | Asks for a part number, then reads `data/sample_quotes.csv` |
| Run the model experiment | `python -m quote_assistant.model` | Extracts the Northwind sample quote (RAW + VALIDATED). Needs the server named by `MODEL_PROVIDER` running (sections 4–6) |
| Run without activating the venv | `.venv/bin/python -m quote_assistant.main` | Same result as activating first |
| Open a Python shell to test ideas | `python` | Type `exit()` to leave |
| Load a file, then stay in the shell | `python -i -m quote_assistant.main` | Useful for calling `load_quotes(...)` by hand |
| Build the SQLite database | `python -m quote_assistant.database` | Writes `quotes.db` in the project root (git-ignored); safe to rerun |
| Summarize the sample email | `python -m scripts.summarize` | Uses LM Studio (Mac) |
| Run a lesson experiment | `python experiments/hf_practice.py` | Practice code; not part of the app |
| Run all tests | `python -m pytest tests` | Add `-q` for a short summary |
| Lint and auto-fix | `ruff check .` / `ruff check . --fix` | Run before committing |
| Run the extraction eval | `python -m evals.run_eval --runs 3` | `--model`, `--cases E01`, `--split dev`; see the README. On the Mac, `--model` must be an LM Studio model (e.g. `qwen/qwen3-14b`); results are not comparable with the 4.4 runs on `qwen3.6:35b` |

Run every command from the project root. App code lives in `quote_assistant/`, so start it as a module with `-m` (`quote_assistant.main`, not `quote_assistant/main.py`). That way imports like `from quote_assistant.model import ...` resolve.

## 4. Model settings per machine (env files)

The operating system only picks which env file is read: `.env.mac` on macOS, `.env.linux` on Linux. The file's contents pick the model server, so the same code runs on both machines. Both files are git-ignored (they can hold API keys); copy `.env.example` to create one.

| Setting | Mac (LM Studio) | Linux (Ollama) |
| --- | --- | --- |
| `MODEL_PROVIDER` | `"lmstudio"` | `"ollama"` |
| `MODEL_HOST` | `"http://127.0.0.1:1234"` | `"http://localhost:11434"` |
| `MODEL` | `"qwen/qwen3-14b"` | `'qwen3.6:35b'` |

| Task | Command | Notes |
| --- | --- | --- |
| Create the env file | `cp .env.example .env.mac` (or `.env.linux`) | Then edit the three settings above |
| Check what the code will use | `python -c "from quote_assistant import config; print(config.MODEL_PROVIDER, config.LLM_MODEL_HOST, config.LLM_MODEL)"` | `None` means the file or a setting is missing |
| Use the workstation's Ollama from the Mac | In `.env.mac`: `MODEL_PROVIDER="ollama"`, `MODEL_HOST="http://<workstation-host>:11434"`, `MODEL='qwen3.6:35b'` | The workstation must listen on all interfaces (section 6) |

If a setting is missing, the first model call stops with `RuntimeError: Model settings in .../.env.mac: ...` naming what to fix. Code that never calls a model (rules, API search, tests) runs without an env file.

## 5. LM Studio (Mac)

On the Mac, models run in LM Studio, which serves on `http://127.0.0.1:1234`. Start its server and load the model in the LM Studio app first.

| Task | Command | Notes |
| --- | --- | --- |
| Check that the server is reachable | `curl http://127.0.0.1:1234/v1/models` | `qwen/qwen3-14b` should be listed, spelled exactly as in `.env.mac` |
| Extract the sample quote | `python -m quote_assistant.model` | Expected: `RAW: {...}` then `VALIDATED: ...` |
| Summarize the sample email | `python -m scripts.summarize` | Always uses LM Studio (not yet switched by `MODEL_PROVIDER`) |
| Run the eval on the Mac's model | `python -m evals.run_eval --runs 1` | Uses `MODEL` from `.env.mac` |
| Run one eval case | `python -m evals.run_eval --cases E01` | |
| Look up an `lmstudio` function | `python -c "import lmstudio as lms; help(lms.Chat)"` | Press `q` to quit. Or Cmd+click the name in the editor |

## 6. Ollama (models)

The models run in Ollama at `http://localhost:11434`. `localhost` means the machine that is running Python.

Note (2026-11-18): the `ollama` command was not found in this Mac's terminal. Either install Ollama, or start the Ollama app and make sure its command-line tool is on your `PATH`.

| Task | Command | Notes |
| --- | --- | --- |
| Start the server | `ollama serve` | Not needed if the Ollama app is already running |
| Check that the server is reachable | `curl http://localhost:11434/api/version` | Prints a version number. "Connection refused" means the server is off |
| List downloaded models | `ollama list` | Expected: `qwen3.5:9b`, `qwen3.6:35b`, `local-coder` |
| Show loaded models | `ollama ps` | Lists models currently in memory |
| Download a model | `ollama pull qwen3.5:9b` | |
| Chat with a model in the terminal | `ollama run qwen3.5:9b` | Type `/bye` to exit |
| Show a model's details | `ollama show qwen3.5:9b` | Context length, parameters, template |
| Unload a model from memory | `ollama stop qwen3.5:9b` | |
| Remove a model | `ollama rm <model>` | Deletes the downloaded files |
| Use the workstation's Ollama from Python | Set `MODEL_HOST="http://<workstation-host>:11434"` in the env file (section 4) | The code reads `MODEL_HOST`, not `OLLAMA_HOST`. The workstation must listen on all interfaces (next row) |
| Let other machines reach this server | `OLLAMA_HOST=0.0.0.0 ollama serve` | Run this on the workstation |

## 7. API server (FastAPI + uvicorn)

`api.py` is the FastAPI app; `uvicorn` is the program that runs it. In `uvicorn quote_assistant.api:app`, `quote_assistant.api` is the module path (`quote_assistant/api.py` without `.py`) and `app` is the `FastAPI()` variable inside it. The server runs until you stop it, so use a second terminal for the calls.

| Task | Command | Notes |
| --- | --- | --- |
| Start the server (development) | `uvicorn quote_assistant.api:app --reload` | Restarts on every save. Serves `http://127.0.0.1:8000` |
| Start without activating the venv | `uv run uvicorn quote_assistant.api:app --reload` | |
| Start on another port | `uvicorn quote_assistant.api:app --reload --port 8001` | Use when 8000 is already taken |
| Let other machines reach it | `uvicorn quote_assistant.api:app --host 0.0.0.0` | Same idea as `OLLAMA_HOST=0.0.0.0` (section 6) |
| Stop the server | `Ctrl+C` | In the terminal running uvicorn |
| Check that it is up | `curl http://127.0.0.1:8000/ping` | Expected: `{"status":"ok"}` |
| Open the interactive docs | `http://127.0.0.1:8000/docs` | In a browser; try each endpoint there |
| Search by part number (T01) | `curl "http://127.0.0.1:8000/quotes?part_number=TRAIN-PN-001"` | Quote the URL: the shell treats `?` and `&` specially |
| Cheapest offer (T02) | `curl "http://127.0.0.1:8000/cheapest?part_number=TRAIN-PN-001&requested_quantity=1&condition=OH&currency=USD&sale_basis=OUTRIGHT"` | Add `-i` to see the status code and headers |
| Run every contract case over HTTP | `python -m scripts.api_client` | Server must be running; prints OK or MISMATCH per case |
| Test the API without a server | `python -m pytest tests/test_api.py` | Uses FastAPI's `TestClient` |

## 8. Git

| Task | Command |
| --- | --- |
| See what changed | `git status` |
| See the exact line changes | `git diff` |
| Get the latest from GitHub | `git pull` |
| Stage files | `git add <file>` |
| Commit | `git commit -m "message"` |
| Push to GitHub | `git push` |
| See recent history | `git log --oneline -10` |
| Discard changes to one file | `git restore <file>` (cannot be undone) |

## 9. Claude Code learning commands

Type these inside Claude Code. They are defined in `.claude/commands/`.

| Command | Use it to |
| --- | --- |
| `/lesson` or `/lesson 2.2` | Start or continue a curriculum lesson |
| `/checkpoint` | Check and record that a lesson is done |
| `/learn` | Start a short learning session |
| `/hint` | Make a prediction first, then get hints one at a time |
| `/debug` | Debug by testing your own guesses about the cause |
| `/autopsy` | Write up what you learned from a bug you fixed |
| `/read` | Work through unfamiliar code, one question at a time |
| `/explain` | Explain a concept from memory |
| `/api` | Study a library or API (for example, `pydantic`) |
| `/arch` | Design a feature through an interview |
| `/explore` | Compare design options |
| `/test` | Work out tests before you write the code |
| `/learn-review` | Get your code reviewed without it being rewritten |
| `/retrieve` | Do a short review drawn from your learning logs |
| `/model` | Switch the Claude model |
| `! <command>` | Run a shell command from the Claude Code prompt |
