# Week 03 code — setup and run

- [session05.ipynb](session05.ipynb): every example from [Session 05](../session-05.md), one section per cell group.
- [llm.py](llm.py): the reference `ask()` function from section 10.
- [requirements.txt](requirements.txt): the Python dependencies.
- [.env.example](.env.example): the environment variables, with placeholders.

## Get API keys

You need an OpenAI API key for the session. Practice exercise 8 also uses an Anthropic API key. Use the keys your instructor gives you, or create your own on the [OpenAI platform](https://platform.openai.com/) and in the [Claude Console](https://platform.claude.com/).

Every call costs money. Set a low spending limit on any key you create, and keep each experiment small.

## Install

Copy this folder to `student-work/YOUR-USERNAME/week-03/`, then run these commands from inside your copy.

### Windows / PowerShell

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

### macOS / Linux

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and replace the placeholders with your real keys. `.env` is listed in the repository’s `.gitignore`, so Git won’t commit it. Never paste a key into the notebook, a screenshot, or a chat message.

## Run the notebook

1. Open the folder in VS Code and install the **Jupyter** extension if you don’t have it.
2. Open `session05.ipynb`.
3. Click **Select Kernel** in the top right and choose the `.venv` you created.
4. Run the cells from the top. The setup cell must run first.

`load_dotenv()` looks for `.env` in the notebook’s folder and its parent folders, so keep `.env` next to the notebook.

## Run the `ask()` function

```powershell
.venv\Scripts\python.exe llm.py
```

On macOS/Linux, use `.venv/bin/python llm.py`. It prints a one-sentence greeting from the model.

## Before you commit

Run `git status` and check that `.env` isn’t listed. Commit `.env.example`, never `.env`.
