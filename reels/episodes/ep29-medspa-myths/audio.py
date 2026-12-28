"""ep29 Med spa myths: soft lo-fi bed 84 BPM F major, buzzer on each MYTH stamp, bright chime on each FACT."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 47.0
T = {"rounds": [[0.5, 5.2], [14.1, 18.9], [27.2, 31.9]], "logo": 38.9}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def buzz(): d = .35; return np.sign(np.sin(2 * np.pi * 110 * tt(d))) * env_exp(d, 6) * .25
M = Mix(DUR)
groove(M, 0.3, 38.9, 84, [[65, 69, 72], [62, 65, 69], [58, 62, 65], [60, 64, 67]], gain=.32, swing=.15)
for m, f in T["rounds"]:
    M.add(buzz(), m + 1.1, .35)
    for i, n in enumerate([84, 88, 91]): M.add(bell(note(n), 1.0), f + .2 + i * .08, .12)
logo_sting(M, T["logo"], root=65, tail=8)
M.write("audio.wav"); print("ok")
