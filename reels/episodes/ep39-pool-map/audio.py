"""ep39 Pool map: movie-trailer 96 BPM, D minor drones and phone-ring chaos, then D major as pins turn blue, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 43.9
pins = [round(22.2 + i * 0.37, 2) for i in range(12)]
T = {"calls": [8.0, 8.5, 9.1, 9.6, 10.2, 10.7, 11.3, 11.8, 12.4], "texts": 16.5, "pick": 18.6, "tap": 20.2,
     "pins": pins, "booked": 26.4, "coming": 27.9, "bot": 29.5, "weeks": [31.0, 32.0, 33.0, 34.0], "logo": 37.1}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
Dm, Bb, F, C_ = [62, 65, 69], [58, 62, 65], [65, 69, 72], [60, 64, 67]
D, G, A, Bm = [62, 66, 69], [67, 71, 74], [69, 73, 76], [59, 62, 66]
M = Mix(DUR)
M.add(impact(), 0.05, .4); M.add(impact(), 6.1, .3)
groove(M, 0.2, T["texts"] - .2, 96, [Dm, Bb, F, C_], gain=.16, drums=False)
groove(M, T["texts"], T["logo"] - .2, 96, [D, G, Bm, A], gain=.22)
for t in T["calls"]: M.add(ring(.35, 1300), t, .12)
M.add(riser(1.2), T["texts"] - 1.2, .2); M.add(impact(), T["texts"], .3)
M.add(pop(900), T["tap"], .3)
for i, t in enumerate(T["pins"]): M.add(blip(note(74 + (i % 6) * 2), .1), t, .16)
M.add(impact(), T["booked"], .35); M.add(bell(note(86), 1.0), T["booked"], .16)
M.add(impact(), T["coming"], .3)
M.add(whoosh(.6), T["bot"] - .3, .2)
for i, t in enumerate(T["weeks"]): M.add(bell(note(81 + 2 * i), .5), t, .13)
logo_sting(M, T["logo"], root=62, tail=7)
M.write("audio.wav"); print("ok")
