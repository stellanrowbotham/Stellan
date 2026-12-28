"""ep45 Wedding quest: 128 BPM C major chiptune-ish groove, coin blips per vendor, power-up arpeggio, level-up fanfare, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 42.6
T = {"title": 0.5, "go": 6.5, "chaos": 7.6, "drop": 13.4, "grab": 15.0, "chips": [17.2, 19.0, 21.6],
     "named": [24.3, 25.6, 27.2], "rest": [27.7, 27.9, 28.1, 28.3, 28.5, 28.7, 28.9, 29.1, 29.2], "lvl": 29.4, "relief": 30.6, "logo": 34.8}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
C_, Am, F_, G_ = [60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]
M = Mix(DUR)
groove(M, 0.2, T["go"], 128, [C_, Am, F_, G_], gain=.12, drums=False)
groove(M, T["go"], T["logo"] - .2, 128, [C_, Am, F_, G_], gain=.19)
M.add(impact(), T["go"], .3)
for k in range(6): M.add(blip(note(52 - k), .1), T["chaos"] + .5 + k * .7, .12)
for k, m in enumerate([72, 76, 79, 84, 88]): M.add(blip(note(m), .09), T["drop"] + k * .08, .16)
M.add(bell(note(91), .8), T["grab"], .18)
for i, c in enumerate(T["chips"]): M.add(blip(note(79 + 2 * i), .12), c, .15)
for t in T["named"] + T["rest"]: M.add(blip(note(88), .07), t, .13); M.add(blip(note(93), .07), t + .06, .12)
for k, m in enumerate([72, 76, 79, 84]): M.add(bell(note(m), .7), T["lvl"] + k * .12, .15)
M.add(impact(), T["lvl"], .3)
logo_sting(M, T["logo"], root=60, tail=7)
M.write("audio.wav"); print("ok")
