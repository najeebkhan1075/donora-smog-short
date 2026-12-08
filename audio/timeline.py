# Donora Killer Smog picture/sound timeline. DUR is measured voice.wav.
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 65.469 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json)
SENT = {0: 0.0, 1: 4.577, 2: 9.639, 3: 13.931, 4: 17.682, 5: 21.09, 6: 23.016,
        7: 26.253, 8: 30.431, 9: 33.726, 10: 37.961, 11: 39.345, 12: 42.754,
        13: 46.219, 14: 51.424, 15: 56.77, 16: 61.119}

# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[1]                       # setting: Donora 1948
SETTING_END = SENT[3]                    # wind stopped / inversion
HOOP = SENT[2]
SLIP = SENT[2]                           # mills pour fumes
BURST = 30.431                           # Luckily, doctors/firefighters
BURST_SENT = 33.726                      # Unluckily, fog too thick
BLAST = SENT[8]                          # oxygen door to door
WALL = 35.685                            # driving nearly impossible
GALLONS = SENT[3]                        # wind stopped
WAVE = SENT[12]                          # rain washes air away
TEA = 26.923                             # children marched (parade)
WAKE = SENT[14]                          # investigators
SNAP = 48.46                             # soup-pot lid settles
DIED2 = SENT[15]
LUCKILY = SENT[8]
UNLUCKY = SENT[9]
VAT = SENT[13]                           # soup-pot analogy
HOOPS = SENT[13]
STRAIN = 48.036                          # soup-pot
BALLOON = 44.015                         # rain
POP = 44.689                             # washed away
AFTER = SENT[14]                         # investigators / consequence
CENTURY = SENT[16]
THEATRE = SENT[16]                       # museum today
STILL = SENT[16]
END = DUR

# music dropout: silent through the plainly stated loss (twenty died,
# thousands ill), returning with the rain. Respectful.
QUAKE = 37.961                           # "Twenty people died."
DROPOUT_START = QUAKE
RETURN = SENT[12]                        # rain finally washed...
CRASH = SNAP
BOWL_ANALOGY = SENT[13]
LAKE = SENT[16]

SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
