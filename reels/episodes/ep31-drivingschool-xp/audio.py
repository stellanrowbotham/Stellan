"""ep31 Driving school XP: chiptune-ish groove 128 BPM A minor→C, coin blips on XP, level-up bells, horn on start, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 49.5
T = {"go": 4.3, "lv": [5.9, 14.3, 22.7],
     "times": 9.1, "tap": 10.46, "booked": 11.18, "xp1": 12.0,
     "moved": 17.26, "slot": 19.3, "rebooked": 20.3, "combo": 21.5,
     "remind": 25.34, "forgets": 28.3, "arrive": 30.1, "pilot": 33.4, "logo": 40.6}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def horn(): d = .45; t = tt(d); return (np.sign(np.sin(2*np.pi*392*t)) * .5 + np.sign(np.sin(2*np.pi*494*t)) * .5) * np.minimum(1, t*40) * env_exp(d, 3) * .25
def coin(m): return blip(note(m), .08)
M = Mix(DUR)
M.add(horn(), T["go"], .5); M.add(impact(2.0), T["go"] + .1, .35)
groove(M, 0.2, T["arrive"] + .2, 128, [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 56, 59]], gain=.3, swing=0)
groove(M, T["pilot"] - .6, T["logo"], 100, [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]], gain=.26, drums=False)
for t in T["lv"]: M.add(whoosh(.6), t - .25, .22)
for t in [T["tap"], T["slot"]]: M.add(pop(1000), t, .25)
for t, base in [(T["xp1"], 84), (T["combo"], 86), (T["forgets"], 88)]:
    M.add(coin(base), t, .25); M.add(coin(base + 7), t + .08, .25)
for t in [T["booked"], T["rebooked"]]:
    for i, n in enumerate([76, 79, 84]): M.add(bell(note(n), .8), t + i * .07, .1)
M.add(ring(.5, 1200), T["moved"], .12)
for i, n in enumerate([72, 76, 79, 84, 88]): M.add(bell(note(n), 1.2), T["arrive"] + .2 + i * .1, .12)
M.add(crowd(2.5), T["arrive"] + .3, .18)
logo_sting(M, T["logo"], root=60, tail=8)
M.write("audio.wav"); print("ok")
