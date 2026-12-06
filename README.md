# MasterBot External Coder

AI coding agent that turns a user coding request into a **minimal, correct, tested, documented, and versioned** patch.

Operates on repositories owned by / associated with **ljrseals-dev**.

> Current version: **0.2.0** (scaffold + secrets + memory subsystems)

## Quick start

```bash
# Clone
git clone https://github.com/ljrseals-dev/masterbot-external-coder.git
cd masterbot-external-coder

# (Optional) create virtual environment
python3.11 -m venv .venv
source .venv/bin/activate   # or Windows equivalent

# Install in editable mode (once package internals exist)
# pip install -e ".[dev]"

# Run the agent (stub)
./scripts/run.sh
```

## Project layout

```
masterbot-external-coder/
├── VERSION
├── CHANGELOG.md
├── LICENSE
├── README.md
├── AGENTS.md
├── pyproject.toml
├── .env.example            # template – never commit real .env
├── .gitignore
├── .gitattributes
├── config/
│   └── agent.yaml
├── src/masterbot/
│   ├── __init__.py
│   ├── core/               # shared types
│   ├── memory/             # conversation memory stores
│   └── secrets/            # safe secrets loading
├── scripts/
│   └── run.sh
├── memory/                 # optional file-backed memory (gitignored)
├── docs/
└── tests/
```

## Secrets

- Copy `.env.example` → `.env` and fill values locally.
- Real secrets must never be committed or logged.
- Use `masterbot.secrets.load_secrets()` / `get_secret()`.

## Memory

- In-memory store (default) or file-backed JSONL store.
- Configured via `config/agent.yaml` or environment.
- Never store tokens or secrets in memory.

## Configuration

Edit `config/agent.yaml` for model, test, and lint commands:

- `{{MODEL_NAME}}` – LLM backend
- `{{TEST_CMD}}` – project test command (TODO)
- `{{LINT_CMD}}` – project lint command (TODO)

## Development status

This is the **v0.1.0 scaffold**. The `masterbot` package contains no runtime logic yet. Future work will implement the full agent loop described in `AGENTS.md`.

## License

MIT © ljrseals-dev
