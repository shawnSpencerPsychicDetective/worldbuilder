# Worldbuilder Lore Generator

A small multi-agent worldbuilding engine that generates, improves, stores, summarizes, and renders fictional lore with LLM backends.

## What it does

This project builds a persistent "world" made of structured lore entries and categories such as:

* locations
* factions
* religions
* history
* technology
* cultures
* events
* open threads

It uses a generator agent plus several critic agents to iteratively improve the lore for:

* novelty
* story potential
* realism
* consistency

The result is stored as a `.world` pickle file and can be rendered to Markdown for easier reading.

## Main features

* Generate new lore from a seed phrase or from scratch
* Expand an existing world over multiple iterations
* Critique and refine lore automatically
* Save worlds to disk
* Summarize a world into a short title + summary
* Render a world into readable Markdown and open it in a browser
* Support multiple LLM providers through OpenAI-compatible clients

## Architecture overview

### Core flow

1. `generator.py`

   * Creates new lore entries with a structured JSON schema
2. `lore\_improvement.py`

   * Runs the lore through novelty, realism, and story critics
3. `consistency.py`

   * Checks whether new lore contradicts existing lore
4. `world.py`

   * Creates, loads, and updates persistent world files
5. `build.py` / `build\_world.py`

   * Orchestrates generation and repeated expansion
6. `displayer.py`

   * Converts saved lore into Markdown and opens it in the browser
7. `summarize.py`

   * Produces a compact title and summary for a world
8. `worldbuilder\_cli.py`

   * Simple command-line interface for managing worlds

### LLM adapters

`adapters.py` provides adapter classes for:

* Ollama
* OpenRouter
* Google Gemini / AI Studio
* DeepSeek

Each adapter uses an OpenAI-compatible chat-completions interface.

## Project structure

```text
.
├── adapters.py
├── agent.py
├── build.py
├── build\_world.py
├── consistency.py
├── critics.py
├── displayer.py
├── generator.py
├── lore\_improvement.py
├── summarize.py
├── world.py
└── worldbuilder\_cli.py
```

## Requirements

Install the Python dependencies used across the codebase:

```bash
pip install openai python-dotenv json-repair markdown
```

Depending on the backend you use, you may also need:

```bash
pip install google-genai
```

## Environment variables

Create a `.env` file with the keys relevant to your chosen provider.

### Ollama

```env
OLLAMA\_BASE\_URL=http://localhost:11434/v1
OLLAMA\_API\_KEY=ollama
```

### OpenRouter

```env
OPENROUTER\_API\_KEY=your\_key\_here
OPENROUTER\_BASE\_URL=https://openrouter.ai/api/v1
OPENROUTER\_SITE\_URL=http://localhost
OPENROUTER\_APP\_NAME=Worldbuilder
```

### Google AI Studio / Gemini

```env
GOOGLE\_API\_KEY=your\_key\_here
GOOGLE\_BASE\_URL=https://generativelanguage.googleapis.com/v1beta/openai/
```

### DeepSeek

```env
DEEPSEEK\_API\_KEY=your\_key\_here
DEEPSEEK\_BASE\_URL=https://api.deepseek.com
```

## Setup

1. Create and activate a virtual environment.
2. Install dependencies.
3. Create these folders and files if they do not already exist:

```bash
mkdir -p worlds markdowns
```

4. Initialize the world counter file expected by `world.py`:

```python
import pickle
with open("worlds/last\_number.bin", "wb") as f:
    pickle.dump(0, f)
```

## Usage

### Run the CLI

```bash
python worldbuilder\_cli.py
```

### Available commands

* `create`  
Create a new world from a seed phrase.
* `expand <world>`  
Expand an existing world by one or more iterations.
* `open <world>`  
Render the world to Markdown and open it in your browser.
* `summarize <world>`  
Generate a compact title and summary.
* `list`  
Show saved world files.
* `exit`  
Quit the CLI.

## How generation works

The generator produces JSON with this shape:

```json
{
  "summary": "string",
  "new\_lore\_entry": "string",
  "new\_facts": {
    "locations": {},
    "factions": {},
    "religions": {},
    "history": {},
    "technology": {},
    "cultures": {},
    "events": {}
  },
  "new\_open\_threads": \[]
}
```

That output is then refined by the critic pipeline:

* `check\_novelty()`
* `check\_story()`
* `check\_realism()`
* `check\_consistency()`

If a critic score is too low, the lore is regenerated using the feedback suggestion.

## Notes on persistence

World data is stored with Python `pickle` in files like:

```text
worlds/world\_01.world
```

Rendered Markdown is stored in:

```text
markdowns/world\_01.md
```

## Known implementation quirks

A few parts of the code would benefit from cleanup:

* The CLI world-name parsing uses `lstrip()` / `rstrip()` in a way that may behave unexpectedly for filenames.
* `generate\_markdown()` and some CLI paths assume folders already exist.
* The `Agent` class currently only uses DeepSeek as its default adapter in `agent.py`.
* `\_clean\_output()` strips everything outside the first `{...}` block, which is good for JSON output but may be too aggressive for plain text responses.

## Potential Future Improvements

* Add a proper config file for provider selection
* Replace `pickle` with a safer, human-readable format like JSON
* Add input validation for CLI commands
* Add unit tests for world creation, update logic, and adapter output cleaning
* Fix path handling with `pathlib`
* Add a requirements file or `pyproject.toml`
* Add logging instead of `print()` for better diagnostics
* Integrate RAG for better performance and context optimization
* Build a GUI
* More agents for better quality control via ensemble

