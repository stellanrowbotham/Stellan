"""ep44 Snow route: 92 BPM F major cozy winter groove (sleigh-bell ticks), scrape per driveway, flashback phone rings, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 45.4
T = {"clears": [3.6, 4.8, 6.0, 14.4, 17.0, 19.6, 26.5, 28.6, 30.2, 31.6, 32.8, 34.0], "fb": 7.0, "fb_end": 13.6,
     "rings": [7.6, 8.6, 9.5, 10.5, 11.4, 12.4], "text": 15.9, "chips": [21.0, 23.2, 26.4], "zero": 35.7, "logo": 37.7}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
F_, Dm, Bb, C_ = [65, 69, 72], [62, 65, 69], [58, 62, 65], [60, 64, 67]
M = Mix(DUR)
groove(M, 0.0, T["fb"], 92, [F_, Dm, Bb, C_], gain=.16)
groove(M, T["fb_end"], T["logo"] - .2, 92, [F_, Dm, Bb, C_], gain=.17)
rng = np.random.default_rng(5)
beat = 60 / 92
t = 0.0
while t < T["logo"]:
    if not (T["fb"] <= t < T["fb_end"]): M.add(rng.uniform(-1, 1, len(tt(.04))) * env_exp(.04, 90), t + beat / 2, .035)
    t += beat
for c in T["clears"]:
    n = rng.uniform(-1, 1, len(tt(.5))); n = np.convolve(n, np.ones(20) / 20, mode="same") * env_exp(.5, 6)
    M.add(n * 2.5, c - .35, .12); M.add(bell(note(84), .4), c, .1)
for r in T["rings"]: M.add(ring(.45, 1150), r, .14)
M.add(pop(800), T["text"], .25)
for i, c in enumerate(T["chips"]): M.add(bell(note(77 + 3 * i), .5), c, .13)
M.add(impact(), T["zero"], .3)
logo_sting(M, T["logo"], root=65, tail=7)
M.write("audio.wav"); print("ok")
