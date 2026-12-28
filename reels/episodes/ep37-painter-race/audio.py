"""ep37 Painter race: sporty 124 BPM G major, start horn, message blips per lane, crowd on the win, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 44.6
T = {"go": 4.2, "dry0": 4.2, "dry1": 28.0, "l1waits": [9.6, 11.3], "l2msgs": [17.9, 20.7], "reply": 24.2, "win": 26.2,
     "bot": 28.6, "steps": [30.6, 32.3, 34.0], "logo": 37.2}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
G, Em, C_, D = [67, 71, 74], [64, 67, 71], [60, 64, 67], [62, 66, 69]
M = Mix(DUR)
M.add(impact(), 0.05, .3)
groove(M, 0.2, T["go"], 124, [G, D], gain=.14, drums=False)
groove(M, T["go"], T["win"], 124, [G, Em, C_, D], gain=.2)
groove(M, T["win"] + .4, T["logo"] - .2, 124, [C_, D, G, Em], gain=.22)
M.add(ring(.5, 440), T["go"] - .1, .25); M.add(whoosh(.6), T["go"], .25)
for t in T["l1waits"]: M.add(blip(note(52), .2), t, .15)
for i, t in enumerate(T["l2msgs"]): M.add(blip(note(79 + 3 * i), .12), t, .22)
M.add(bell(note(86), .8), T["reply"], .18); M.add(bell(note(91), .8), T["reply"] + .1, .14)
M.add(riser(1.0), T["win"] - 1.0, .2); M.add(impact(), T["win"], .35); M.add(crowd(3.0), T["win"], .25)
for i, t in enumerate(T["steps"]): M.add(pop(800 + 150 * i), t, .22)
logo_sting(M, T["logo"], root=67, tail=7)
M.write("audio.wav"); print("ok")
