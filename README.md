# 👏 clap

> Double clap → your entire dev environment opens. Like Tony Stark.

Double clap near your Mac → your configured apps launch + JARVIS greets you.

---

## Install

Recommended (handles PATH automatically):

```bash
brew install pipx && pipx ensurepath
pipx install clap-launcher
```

Or with pip (you may need to add the install directory to your PATH):

```bash
pip3 install clap-launcher
```

Or with the install script:

```bash
curl -fsSL https://raw.githubusercontent.com/jaryd-hermann/daddys-home/main/install.sh | bash
```

---

## Setup

```bash
clap setup
```

Interactive wizard — pick your apps, voice, greeting, and sensitivity. Takes 30 seconds.

---

## Start

```bash
clap start
```

Double clap → apps launch, greeting plays.

```
👏  Listening for double clap...
    Will open: Cursor, Claude, Terminal
    Threshold: 0.15
    Press Ctrl+C to stop

👏👏 Double clap detected! Launching...
```

---

## All Commands

| Command | What it does |
|---------|-------------|
| `clap setup` | Interactive setup wizard |
| `clap start` | Start listening for double claps |
| `clap calibrate` | Live mic levels to tune sensitivity |
| `clap config` | Show current configuration |

---

## Tune Sensitivity

If clap detection is too sensitive or not sensitive enough:

```bash
clap calibrate
```

Watch the live RMS levels as you clap. Then run `clap setup` and pick the right sensitivity, or edit `~/.clap/config.json` directly:

```json
{
  "threshold": 0.15
}
```

Lower = more sensitive. Higher = requires louder clap.

---

## Config File

Lives at `~/.clap/config.json`. Edit directly if needed.

```json
{
  "apps": [
    "/Applications/Cursor.app",
    "/Applications/Claude.app",
    "/System/Applications/Utilities/Terminal.app"
  ],
  "voice": "Daniel",
  "greeting": "Welcome back sir. What are we doing today?",
  "threshold": 0.15
}
```

**Voices:** `Daniel` (British), `Alex` (US Male), `Samantha` (US Female), or `null` for no voice.

---

## Requirements

- macOS (uses `say` command and `open` for app launching)
- Python 3.9+
- Mic access (macOS will prompt on first run)

---

## Run on Startup

To have `clap` run automatically when you log in, add it as a login item or create a launchd plist:

```bash
# Quick option — add to your shell profile
echo "clap start &" >> ~/.zshrc
```

Or for a proper background daemon, see the `launchd` setup in the wiki.

---

## License

MIT
