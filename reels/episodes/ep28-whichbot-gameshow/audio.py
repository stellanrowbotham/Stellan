"""ep28 Which Bot First: game-show fanfare, 124 BPM Bb major bed, door-open dings x6, ticking clock before the lock-in, applause."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 40.0
T = {"doors": [8.7, 11.8, 14.4, 17.5, 20.6, 23.9], "lock": 26.8, "logo": 31.0}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def tick(): d = .04; return hp(noise(d)) * env_exp(d, 120) * .5
M = Mix(DUR)
for i, m in enumerate([70, 74, 77, 82, 86]): M.add(bell(note(m), 1.0), 0.1 + i * .09, .12)   # show fanfare
M.add(crowd(2.5), 0.3, .25)
groove(M, 0.8, 26.6, 124, [[58, 62, 65], [63, 67, 70], [65, 69, 72], [58, 62, 65]], gain=.36)
for i, x in enumerate(T["doors"]): M.add(whoosh(.4), x - .2, .18); M.add(bell(note(79 + i * 2), .8), x, .15)
for k in range(8): M.add(tick(), T["lock"] + k * .5, .45)                                    # thinking clock
M.add(crowd(2.5), T["lock"] + 2.8, .3)
logo_sting(M, T["logo"], root=58, tail=8)
M.write("audio.wav"); print("ok")
