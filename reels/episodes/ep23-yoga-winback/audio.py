"""ep23 We miss you, Jamie: soft ambient 72 BPM D major, clock ticks spinning days, phone buzz, warm return."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 32.5
T = {"spin": [0.6, 5.6], "couch": 6.2, "buzz": 12.3, "msg": 12.6, "reply": 15.8, "back": 18.4, "steps": [20.0, 21.6, 23.0], "logo": 24.9}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def tick(): d = .04; return hp(hp(noise(d))) * env_exp(d, 120) * .5
def soft(f, d=1.4): t = tt(d); return np.sin(2*np.pi*f*t) * np.exp(-t * 2.5) * (1 - np.exp(-t * 150))
M = Mix(DUR)
M.add(fade(lowpass(noise(DUR), .015), 2, 2), 0, .2)
k, t = 0, T["spin"][0]
while t < T["spin"][1]: M.add(tick(), t, .25, .2 * np.sin(k)); t += max(.08, .45 - k * .02); k += 1
for i, m in enumerate([62, 66, 69, 74, 69, 66]):
    for r in range(2): M.add(soft(note(m + 12), 1.6), .5 + r * 5.8 + i * .9, .05, -.3 + .1 * i)
for k in range(3): M.add(hp(noise(.12)) * env_exp(.12, 20) * .6, T["buzz"] + k * .18, .3)
M.add(pop(1100), T["msg"] + .2, .3); M.add(pop(800), T["reply"], .3)
groove(M, T["back"] - .2, 24.9, 72, [[62, 66, 69], [67, 71, 74], [64, 67, 71], [69, 73, 76]], gain=.4, drums=False)
for s in T["steps"]: M.add(bell(note(86), 1.2), s, .07)
logo_sting(M, T["logo"], root=62, tail=7.6)
M.write("audio.wav"); print("ok")
