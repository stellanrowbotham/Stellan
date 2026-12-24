"""ep41 Tattoo receipt: 88 BPM E minor lo-fi, thermal-printer chatter per item, stamp hits, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 43.8
T = {"print": 3.0, "items": [5.2, 9.4, 13.0, 17.2, 23.0], "zero": 26.5, "huh": 27.7, "bot": 28.4,
     "steps": [29.0, 31.6, 32.8], "logo": 36.2}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
Em, C_, G_, D_ = [64, 67, 71], [60, 64, 67], [55, 59, 62], [62, 66, 69]
M = Mix(DUR)
groove(M, 0.0, T["logo"] - .2, 88, [Em, C_, G_, D_], gain=.15)
def chatter(t0, n=10):
    rng = np.random.default_rng(int(t0 * 100))
    for k in range(n): M.add(rng.uniform(-1, 1, len(tt(.018))) * env_exp(.018, 220), t0 + k * .045, .09)
chatter(T["print"], 14)
for t in T["items"]: chatter(t - .4, 8); M.add(pop(600), t + .5, .22)
M.add(impact(), T["zero"], .3); M.add(bell(note(83), .9), T["zero"], .14)
M.add(blip(note(88), .15), T["huh"], .15)
M.add(whoosh(.6), T["bot"] - .3, .2)
for i, t in enumerate(T["steps"]): M.add(bell(note(76 + 3 * i), .5), t, .13)
logo_sting(M, T["logo"], root=64, tail=7)
M.write("audio.wav"); print("ok")
