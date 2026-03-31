import sounddevice as sd
import numpy as np
import time
import threading
import json
import sys
import os

from vosk import Model, KaldiRecognizer, SetLogLevel


# Suppress vosk logs
SetLogLevel(-1)


def _get_model():
    """Download and cache the small English vosk model."""
    model_name = "vosk-model-small-en-us-0.15"
    model_dir = os.path.expanduser(f"~/.clap/{model_name}")

    if os.path.exists(model_dir):
        return Model(model_dir)

    # Auto-download
    print("    Downloading speech model (one-time, ~40MB)...", flush=True)
    from vosk import Model
    os.makedirs(os.path.expanduser("~/.clap"), exist_ok=True)

    import urllib.request
    import zipfile
    url = f"https://alphacephei.com/vosk/models/{model_name}.zip"
    zip_path = os.path.expanduser(f"~/.clap/{model_name}.zip")
    urllib.request.urlretrieve(url, zip_path)

    with zipfile.ZipFile(zip_path, 'r') as z:
        z.extractall(os.path.expanduser("~/.clap"))
    os.remove(zip_path)
    print("    ✅ Speech model ready!", flush=True)

    return Model(model_dir)


class ClapDetector:
    def __init__(self, on_trigger, threshold=0.15, wake_phrase="daddy's home"):
        self.on_trigger = on_trigger
        self.threshold = threshold
        self.wake_phrase = wake_phrase.lower()
        self.last_clap_time = None
        self.SAMPLE_RATE = 16000        # 16kHz for vosk compatibility
        self.CLAP_CHUNK = 800           # 50ms at 16kHz
        self.MIN_GAP = 0.15             # min seconds between claps
        self.MAX_GAP = 0.70             # max seconds between claps
        self.cooldown_until = 0         # timestamp when cooldown expires
        self.COOLDOWN_DURATION = 5.0    # seconds before listening again

        # Speech recognition setup
        self.model = _get_model()
        self.recognizer = KaldiRecognizer(self.model, self.SAMPLE_RATE)

    def _trigger(self, source):
        """Fire the trigger callback with cooldown."""
        now = time.time()
        if now < self.cooldown_until:
            return
        self.cooldown_until = now + self.COOLDOWN_DURATION
        self.last_clap_time = None
        threading.Thread(target=self.on_trigger, args=(source,), daemon=True).start()

    def _callback(self, indata, frames, time_info, status):
        if time.time() < self.cooldown_until:
            return

        audio_bytes = indata.tobytes()

        # --- Clap detection (RMS on int16 audio, normalized to 0.0–1.0) ---
        rms = np.sqrt(np.mean((indata.astype(np.float32) / 32768.0) ** 2))
        if rms > self.threshold:
            self._on_clap()

        # --- Speech detection (vosk) ---
        if self.recognizer.AcceptWaveform(audio_bytes):
            result = json.loads(self.recognizer.Result())
            text = result.get("text", "").lower()
            if self._matches_wake_phrase(text):
                self._trigger("voice")
        else:
            partial = json.loads(self.recognizer.PartialResult())
            text = partial.get("partial", "").lower()
            if self._matches_wake_phrase(text):
                self._trigger("voice")
                self.recognizer.Reset()

    def _matches_wake_phrase(self, text):
        """Check if transcribed text contains the wake phrase."""
        if not text:
            return False
        # Match variations: "daddy's home", "daddys home", "daddy is home"
        return ("daddy" in text and "home" in text)

    def _on_clap(self):
        now = time.time()

        if self.last_clap_time is None:
            self.last_clap_time = now
            return

        gap = now - self.last_clap_time
        self.last_clap_time = None

        if self.MIN_GAP <= gap <= self.MAX_GAP:
            self._trigger("clap")
        elif gap > self.MAX_GAP:
            # Too slow — treat second clap as first clap of new attempt
            self.last_clap_time = now

    def listen(self):
        with sd.InputStream(
            samplerate=self.SAMPLE_RATE,
            channels=1,
            dtype="int16",
            blocksize=self.CLAP_CHUNK,
            callback=self._callback
        ):
            while True:
                time.sleep(0.1)
