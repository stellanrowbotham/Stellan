"""ep35 Daycare POV: soft lullaby-pop 90 BPM F major, phone buzzes, notification chimes, staff tap pops, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 41.2
T = {"buzz": 5.4, "n": [6.7, 12.9, 18.2], "react": [9.8, 16.9, 21.7], "staff": 24.0, "taps": [26.5, 26.9, 27.3],
     "chips": [29.5, 30.3, 31.1], "notype": 32.0, "logo": 33.5}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def buzz(): d = .5; t = tt(d); return np.sin(2*np.pi*150*t) * (np.sin(2*np.pi*14*t) > 0) * env_exp(d, 3) * .5
M = Mix(DUR)
M.add(bell(note(84), .6), 0.05, .12)
groove(M, 0.2, T["staff"], 90, [[65, 69, 72], [62, 65, 69], [58, 62, 65], [60, 64, 67]], gain=.2, drums=False)
groove(M, T["staff"], T["logo"] - .2, 90, [[65, 69, 72], [70, 74, 77], [62, 65, 69], [60, 64, 67]], gain=.24)
M.add(buzz(), T["buzz"], .5)
for t in T["n"]:
    M.add(buzz(), t - .35, .3)
    for i, n in enumerate([81, 86]): M.add(bell(note(n), .7), t + i * .09, .1)
for t in T["taps"]: M.add(pop(1100), t, .25)
for i, t in enumerate(T["chips"]): M.add(blip(note(77 + 3 * i), .12), t, .2)
M.add(whoosh(.6), T["staff"] - .3, .22)
logo_sting(M, T["logo"], root=65, tail=7)
M.write("audio.wav"); print("ok")
