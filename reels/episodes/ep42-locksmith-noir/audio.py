"""ep42 Locksmith noir: 76 BPM C minor late-night jazz, rain bed, phone buzz, bot wake, case-closed stamp, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 46.6
T = {"msg": 7.9, "drive": 12.6, "wake": 16.7, "chat": 20.0, "bot1": 20.9, "q": [22.4, 23.7, 24.9], "a": [23.0, 24.3, 25.6],
     "sent": 26.6, "relief": 29.1, "closed": 33.5, "logo": 37.9}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
Cm, Ab, Fm, G_ = [60, 63, 67], [56, 60, 63], [53, 56, 60], [55, 59, 62]
M = Mix(DUR)
rng = np.random.default_rng(42)
rain = rng.uniform(-1, 1, int(T["logo"] * SR)); rain = np.convolve(rain, np.ones(8) / 8, mode="same")
M.add(rain * .5, 0.0, .05)
groove(M, 0.2, T["chat"] - .2, 76, [Cm, Ab, Fm, G_], gain=.14, drums=False)
groove(M, T["chat"], T["logo"] - .2, 76, [Cm, Ab, Fm, G_], gain=.18)
for k in range(3): M.add(blip(note(70), .12), T["msg"] + k * .18, .14)
M.add(riser(1.2), T["wake"] - 1.2, .15); M.add(bell(note(84), .9), T["wake"], .16)
M.add(pop(900), T["bot1"], .22)
for t in T["q"]: M.add(pop(800), t, .2)
for t in T["a"]: M.add(pop(600), t, .18)
M.add(impact(), T["sent"], .25); M.add(bell(note(88), .8), T["sent"], .14)
M.add(impact(), T["closed"], .4)
logo_sting(M, T["logo"], root=60, tail=8)
M.write("audio.wav"); print("ok")
