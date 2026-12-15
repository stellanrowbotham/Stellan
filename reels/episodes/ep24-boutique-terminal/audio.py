"""ep24 > where is my order: boutique retro computer, chill synth-pop 104 BPM A minor, key clicks, success chimes."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 36.0
T = {"q1": 0.6, "a1": 6.6, "q2": 13.4, "a2": 19.6, "poll": 22.6, "logo": 25.5}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def click(): d = .03; return hp(noise(d)) * env_exp(d, 200) * .6
M = Mix(DUR)
for k in range(20): M.add(click(), T["q1"] + k * .14, .22, .2)
for k in range(22): M.add(click(), T["q2"] + k * .13, .22, .2)
for a in (T["a1"], T["a2"]):
    for i, m in enumerate([76, 81, 88]): M.add(blip(note(m), .12), a + i * .08, .18)
groove(M, 0.3, 25.5, 104, [[69, 72, 76], [65, 69, 72], [67, 71, 74], [64, 67, 71]], gain=.42, arp=True)
M.add(pop(900), T["poll"], .3)
logo_sting(M, T["logo"], root=69, tail=10)
M.write("audio.wav"); print("ok")
