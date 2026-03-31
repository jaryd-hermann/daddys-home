import sounddevice as sd
import numpy as np
import time
import threading


class ClapDetector:
    def __init__(self, on_double_clap, threshold=0.15):
        self.on_double_clap = on_double_clap
        self.threshold = threshold
        self.last_clap_time = None
        self.SAMPLE_RATE = 44100
        self.CHUNK = int(44100 * 0.05)  # 50ms chunks
        self.MIN_GAP = 0.15             # min seconds between claps
        self.MAX_GAP = 0.70             # max seconds between claps
        self.cooldown_until = 0         # timestamp when cooldown expires
        self.COOLDOWN_DURATION = 5.0    # seconds before listening again

    def _callback(self, indata, frames, time_info, status):
        if time.time() < self.cooldown_until:
            return
        rms = np.sqrt(np.mean(indata ** 2))
        if rms > self.threshold:
            self._on_clap()

    def _on_clap(self):
        now = time.time()

        if self.last_clap_time is None:
            self.last_clap_time = now
            return

        gap = now - self.last_clap_time
        self.last_clap_time = None

        if self.MIN_GAP <= gap <= self.MAX_GAP:
            # Set cooldown immediately so no more callbacks fire
            self.cooldown_until = now + self.COOLDOWN_DURATION
            # Run callback in a separate thread so we don't block the audio stream
            threading.Thread(target=self.on_double_clap, daemon=True).start()
        elif gap > self.MAX_GAP:
            # Too slow — treat second clap as first clap of new attempt
            self.last_clap_time = now

    def listen(self):
        with sd.InputStream(
            samplerate=self.SAMPLE_RATE,
            channels=1,
            blocksize=self.CHUNK,
            callback=self._callback
        ):
            while True:
                time.sleep(0.1)
