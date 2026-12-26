"""ep43 Review terminal: 104 BPM D minor synthwave, keyboard clatter, approve dings, warning buzz, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 44.2
T = {"cmd": 6.6, "cmd_end": 8.4, "recv": 8.9, "read": 10.0, "stars": 11.6, "draft": 12.8, "wait": 15.4,
     "ok": [19.7, 21.0, 22.1], "ff": 22.6, "ff_end": 24.4, "flag": 24.8, "bot": 29.7, "steps": [30.3, 32.8, 34.6], "logo": 37.1}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
Dm, Bb, F_, C_ = [62, 65, 69], [58, 62, 65], [65, 69, 72], [60, 64, 67]
M = Mix(DUR)
groove(M, 0.2, T["cmd"] - .1, 104, [Dm, Bb, F_, C_], gain=.12, drums=False)
groove(M, T["cmd"], T["logo"] - .2, 104, [Dm, Bb, F_, C_], gain=.18)
rng = np.random.default_rng(3)
def keys(t0, t1, gap=.07):
    t = t0
    while t < t1: M.add(rng.uniform(-1, 1, len(tt(.015))) * env_exp(.015, 260), t, .1); t += gap * (0.7 + .6 * rng.random())
keys(T["cmd"], T["cmd_end"]); keys(T["draft"], T["draft"] + 2.2, .05)
for t in T["ok"]: M.add(bell(note(88), .5), t, .15)
keys(T["ff"], T["ff_end"], .035)
M.add(riser(.8), T["ff_end"] - .8, .12)
for k in range(3): M.add(blip(note(52), .12), T["flag"] + k * .2, .16)
M.add(whoosh(.6), T["bot"] - .3, .2)
for i, t in enumerate(T["steps"]): M.add(bell(note(74 + 3 * i), .5), t, .13)
logo_sting(M, T["logo"], root=62, tail=7)
M.write("audio.wav"); print("ok")
