import subprocess
import threading
import os


def say(text, voice=None):
    """Speak text using macOS say command."""
    if not text:
        return
    cmd = ["say"]
    if voice:
        cmd += ["-v", voice]
    cmd.append(text)
    subprocess.run(cmd)


def open_app(path):
    """Open a macOS app by path. Silently skip if path doesn't exist."""
    if not os.path.exists(path):
        return
    subprocess.Popen(["open", path])


def launch(config):
    """
    Trigger on double clap:
    1. Speak the greeting in a background thread (non-blocking)
    2. Open all configured apps
    """
    greeting = config.get("greeting")
    voice = config.get("voice")

    if greeting and voice != "None" and voice is not None:
        threading.Thread(
            target=say,
            args=(greeting,),
            kwargs={"voice": voice},
            daemon=True
        ).start()
    elif greeting and voice is None:
        threading.Thread(
            target=say,
            args=(greeting,),
            daemon=True
        ).start()

    for app_path in config.get("apps", []):
        open_app(app_path)
