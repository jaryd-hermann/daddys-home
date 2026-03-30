import os
import questionary
from .config import save

# All known apps — only shown to user if installed on their machine
KNOWN_APPS = {
    "Cursor":       "/Applications/Cursor.app",
    "Claude":       "/Applications/Claude.app",
    "Terminal":     "/System/Applications/Utilities/Terminal.app",
    "Warp":         "/Applications/Warp.app",
    "iTerm2":       "/Applications/iTerm.app",
    "VS Code":      "/Applications/Visual Studio Code.app",
    "Xcode":        "/Applications/Xcode.app",
    "Simulator":    "/Applications/Xcode.app/Contents/Developer/Applications/Simulator.app",
    "Safari":       "/Applications/Safari.app",
    "Chrome":       "/Applications/Google Chrome.app",
    "Firefox":      "/Applications/Firefox.app",
    "Arc":          "/Applications/Arc.app",
    "Slack":        "/Applications/Slack.app",
    "Spotify":      "/Applications/Spotify.app",
    "Figma":        "/Applications/Figma.app",
    "Notion":       "/Applications/Notion.app",
    "Linear":       "/Applications/Linear.app",
    "Obsidian":     "/Applications/Obsidian.app",
    "Tower":        "/Applications/Tower.app",
    "Postico":      "/Applications/Postico 2.app",
    "TablePlus":    "/Applications/TablePlus.app",
}


def get_installed_apps():
    """Return only apps that are actually installed."""
    return {name: path for name, path in KNOWN_APPS.items() if os.path.exists(path)}


def run_wizard():
    print("\n👏  Clap Launcher Setup\n")

    installed = get_installed_apps()

    if not installed:
        print("⚠️  No known apps found in /Applications.")
        print("    You can manually edit ~/.clap/config.json to add app paths.\n")
        return

    # ── App picker ──────────────────────────────────────────────────────────
    choices = questionary.checkbox(
        "Which apps should open on double clap? (space to select, enter to confirm)",
        choices=list(installed.keys())
    ).ask()

    if not choices:
        print("\n⚠️  No apps selected. Run 'clap setup' again to configure.\n")
        return

    selected_paths = [installed[name] for name in choices]

    # ── Voice picker ─────────────────────────────────────────────────────────
    voice_choice = questionary.select(
        "Pick a voice for the greeting:",
        choices=[
            "Daniel (British Male) — recommended",
            "Alex (US Male)",
            "Samantha (US Female)",
            "No voice"
        ]
    ).ask()

    voice_map = {
        "Daniel (British Male) — recommended": "Daniel",
        "Alex (US Male)": "Alex",
        "Samantha (US Female)": "Samantha",
        "No voice": None
    }
    voice = voice_map[voice_choice]

    # ── Greeting ─────────────────────────────────────────────────────────────
    greeting = questionary.text(
        "Greeting message:",
        default="Welcome back sir. What are we doing today?"
    ).ask()

    # ── Sensitivity ──────────────────────────────────────────────────────────
    sensitivity_choice = questionary.select(
        "Clap sensitivity (how loud your clap needs to be):",
        choices=[
            "Low  — quiet room, soft clap",
            "Medium — normal environment",
            "High — noisy environment, loud clap"
        ]
    ).ask()

    threshold_map = {
        "Low  — quiet room, soft clap": 0.08,
        "Medium — normal environment": 0.15,
        "High — noisy environment, loud clap": 0.25
    }
    threshold = threshold_map[sensitivity_choice]

    # ── Save ─────────────────────────────────────────────────────────────────
    config = {
        "apps": selected_paths,
        "voice": voice,
        "greeting": greeting,
        "threshold": threshold
    }

    save(config)

    app_names = ", ".join(choices)
    print(f"\n✅  Saved!")
    print(f"    Apps:      {app_names}")
    print(f"    Voice:     {voice or 'None'}")
    print(f"    Threshold: {threshold}")
    print(f"\n    Run 'clap start' to begin listening.\n")
