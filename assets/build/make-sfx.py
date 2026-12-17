"""Generate small chiptune WAVs (square waves) for the JRPG menu."""
import math, struct, sys, wave
out = sys.argv[1]
RATE = 44100

def tone(freq, ms, vol=0.25, duty=0.5, decay=True):
    n = int(RATE * ms / 1000)
    s = []
    for i in range(n):
        t = i / RATE
        v = vol if (t * freq) % 1 < duty else -vol
        env = 1.0
        if decay: env = max(0.0, 1 - i / n) ** 1.5
        a = min(1.0, i / 60)  # tiny attack, avoids clicks
        s.append(v * env * a)
    return s

def silence(ms): return [0.0] * int(RATE * ms / 1000)

def save(name, samples):
    with wave.open(f"{out}/{name}.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x)) * 32767)) for x in samples))

save("cursor", tone(1320, 35, 0.18, 0.25))
save("select", tone(880, 55, 0.22) + tone(1320, 110, 0.22))
save("back",   tone(700, 45, 0.2) + tone(470, 80, 0.2))
save("open",   tone(523, 45, 0.16, 0.25) + tone(659, 45, 0.16, 0.25) + tone(784, 45, 0.16, 0.25) + tone(1047, 110, 0.16, 0.25))
