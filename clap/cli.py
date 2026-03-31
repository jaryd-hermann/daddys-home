import click
import json
import sounddevice as sd
import numpy as np
import time

from .detector import ClapDetector
from .launcher import launch
from .config import load, CONFIG_PATH
from .wizard import run_wizard


@click.group()
def main():
    """👏 clap — double clap to launch your dev environment."""
    pass


@main.command()
def start():
    """Start listening for double claps or 'daddy's home'."""
    config = load()

    if not config or not config.get("apps"):
        click.echo("\n⚠️  No config found. Run 'clap setup' first.\n")
        return

    app_names = [p.split("/")[-1].replace(".app", "") for p in config["apps"]]

    click.echo(f"\n👏  Listening for double clap or \"daddy's home\"...")
    click.echo(f"    Will open: {', '.join(app_names)}")
    click.echo(f"    Threshold: {config['threshold']}")
    click.echo(f"    Press Ctrl+C to stop\n")

    def trigger(source):
        if source == "clap":
            click.echo("👏👏 Double clap detected! Launching...")
        else:
            click.echo("🎤 \"Daddy's home!\" Launching...")
        launch(config)

    try:
        detector = ClapDetector(
            on_trigger=trigger,
            threshold=config["threshold"]
        )
        detector.listen()
    except KeyboardInterrupt:
        click.echo("\n\n👋  Stopped.\n")


@main.command()
def setup():
    """Pick your apps and configure clap."""
    run_wizard()


@main.command("config")
def show_config():
    """Show current config."""
    config = load()
    if config:
        click.echo(f"\n📄  Config at {CONFIG_PATH}\n")
        click.echo(json.dumps(config, indent=2))
        click.echo()
    else:
        click.echo("\n⚠️  No config found. Run 'clap setup'.\n")


@main.command()
def calibrate():
    """
    Show live mic levels to tune your threshold.
    Clap and watch the RMS value — set your threshold just below your clap level.
    Press Ctrl+C to exit.
    """
    SAMPLE_RATE = 44100
    CHUNK = int(SAMPLE_RATE * 0.05)

    click.echo("\n🎙  Calibration mode — clap to see your levels.")
    click.echo("    Your threshold should be set just below your clap's RMS value.")
    click.echo("    Press Ctrl+C to exit.\n")

    def callback(indata, frames, time_info, status):
        rms = np.sqrt(np.mean(indata ** 2))
        bar_length = int(rms * 300)
        bar = "█" * min(bar_length, 50)
        indicator = " ← CLAP" if rms > 0.1 else ""
        print(f"\r  RMS: {rms:.4f}  {bar:<50}{indicator}    ", end="", flush=True)

    try:
        with sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=1,
            blocksize=CHUNK,
            callback=callback
        ):
            while True:
                time.sleep(0.05)
    except KeyboardInterrupt:
        click.echo("\n\n✅  Run 'clap setup' to update your sensitivity setting.\n")
