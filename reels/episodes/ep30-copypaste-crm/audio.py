"""ep30 Copy-paste meltdown: frantic key clicks that speed up, STOP impact, calm groove 96 BPM D major, near-silence, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 51.0
V = [0.4, 6.4, 15.8, 28.4, 37.6]          # voice line starts
CP = [0.08, 0.56, 1.12, 1.6, 2.16, 2.64]   # copy/paste word times in line 1
CP += [3.34 + i * 0.137 for i in range(8)] # sped-up run
T = {"v": V, "cp": [V[0] + x for x in CP], "stop": V[0] + 4.97,
     "fields": [V[1] + x for x in [3.04, 3.76, 4.56, 5.6]], "again": V[1] + 6.96,
     "calc": [V[2] + x for x in [3.36, 5.2, 6.88, 8.72, 10.0]],
     "bot": V[3], "fill": V[3] + 3.2, "quiet": V[4], "logo": 41.6}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def click(): d = .04; return hp(noise(d)) * env_exp(d, 120) * .6
M = Mix(DUR)
for i, c in enumerate(T["cp"]):
    M.add(click(), c, .5); M.add(blip(note(76 + (i % 2) * 5), .1), c + .02, .14)
M.add(riser(2.0), T["stop"] - 2.0, .18)
M.add(impact(2.5), T["stop"], .55)
groove(M, 6.2, 37.4, 96, [[62, 66, 69], [59, 62, 66], [55, 59, 62], [57, 61, 64]], gain=.3, swing=.1)
for c in T["calc"]: M.add(pop(800), c, .18)
M.add(whoosh(.8), T["bot"] + .2, .25)
for i in range(6): M.add(bell(note(81 + [0, 2, 4, 7, 9, 12][i]), .9), T["fill"] + i * .32, .1)
logo_sting(M, T["logo"], root=62, tail=8)
M.write("audio.wav"); print("ok")
