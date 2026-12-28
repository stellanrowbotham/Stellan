"""ep36 Optometrist myths: bright 108 BPM E major, focus-pull swooshes on each flip, text pings, booked bells, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 43.6
T = {"cards": [0.0, 14.6, 23.3], "flips": [7.0, 18.0, 27.8], "demo": 28.4, "rows": [29.2, 29.6, 30.0],
     "sends": [31.0, 31.8, 32.6], "booked": [33.4, 34.0, 34.6], "logo": 36.0}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
E, Cs, A, B = [64, 68, 71], [61, 64, 68], [57, 61, 64], [59, 63, 66]
M = Mix(DUR)
M.add(impact(), 0.05, .35)
groove(M, 0.2, T["demo"], 108, [E, Cs, A, B], gain=.18, drums=False)
groove(M, T["demo"], T["logo"] - .2, 108, [A, B, E, Cs], gain=.24)
for t in T["cards"][1:]: M.add(whoosh(.5), t - .25, .2)
for t in T["flips"]:
    M.add(riser(.6), t - .6, .15); M.add(bell(note(88), .6), t, .14); M.add(bell(note(83), .6), t + .08, .1)
for t in T["rows"]: M.add(pop(900), t, .2)
for i, t in enumerate(T["sends"]): M.add(blip(note(76 + 4 * i), .12), t, .22)
for i, t in enumerate(T["booked"]): M.add(bell(note(83 + 2 * i), .7), t, .15)
logo_sting(M, T["logo"], root=64, tail=7)
M.write("audio.wav"); print("ok")
