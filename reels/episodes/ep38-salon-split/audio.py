"""ep38 Colour salon split screen: chic 100 BPM Bb major, sour buzzes on the left, sparkly ticks on the right, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 42.6
T = {"split": 0.3, "left": 4.6, "walkin": 5.6, "lx": [7.9, 8.6, 11.9], "resched": 13.7, "right": 14.8,
     "rv": [16.2, 17.7, 19.4, 20.8], "plan": 25.0, "bot": 27.2, "steps": [28.4, 30.0, 31.5, 33.6], "logo": 35.4}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
Bb, Gm, Eb, F = [70, 74, 77], [67, 70, 74], [63, 67, 70], [65, 69, 72]
def buzz(): d = .35; t = tt(d); return np.sign(np.sin(2*np.pi*110*t)) * env_exp(d, 6) * .3
M = Mix(DUR)
M.add(whoosh(.5), 0.05, .3); M.add(impact(), .3, .25)
groove(M, 0.3, T["right"] - .2, 100, [Gm, Eb, Gm, F], gain=.16, drums=False)
groove(M, T["right"], T["logo"] - .2, 100, [Bb, Gm, Eb, F], gain=.22)
M.add(pop(600), T["walkin"], .2)
for t in T["lx"]: M.add(buzz(), t, .35)
M.add(impact(), T["resched"], .3)
M.add(whoosh(.5), T["right"] - .25, .2)
for i, t in enumerate(T["rv"]): M.add(bell(note(82 + 2 * i), .5), t, .14)
M.add(bell(note(89), .9), T["plan"], .18); M.add(bell(note(94), .9), T["plan"] + .1, .12)
M.add(whoosh(.6), T["bot"] - .3, .22)
for i, t in enumerate(T["steps"]): M.add(blip(note(77 + 2 * i), .12), t, .22)
logo_sting(M, T["logo"], root=70, tail=7)
M.write("audio.wav"); print("ok")
