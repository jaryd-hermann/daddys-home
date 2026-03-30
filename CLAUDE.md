# CLAUDE.md — Clap Launcher

## What This Is

A macOS CLI tool called `clap`. When the user double claps near their Mac's mic, it:
1. Speaks a greeting using macOS `say` command
2. Opens a configured set of apps

Installable via `pip install clap-launcher`. First-time setup via `clap setup` (interactive terminal wizard). Then `clap start` to run.

---

## Project Structure

```
clap/
├── CLAUDE.md
├── pyproject.toml
├── install.sh
├── README.md
└── clap/
    ├── __init__.py
    ├── cli.py
    ├── detector.py
    ├── launcher.py
    ├── config.py
    └── wizard.py
```

---

## Dependencies

- `sounddevice` — mic input
- `numpy` — RMS calculation
- `questionary` — interactive terminal UI
- `click` — CLI framework

All declared in `pyproject.toml`. Install with `pip install -e .`

---

## Config File Location

User config lives at `~/.clap/config.json`. Created by `clap setup`.

---

## Known macOS Gotchas

- First run will trigger a mic permission dialog — that's expected, user must allow
- `say` command is built into macOS, no install needed
- `open /Applications/Foo.app` is the correct launch command
- Apps that don't exist at their path should be silently skipped at launch time
