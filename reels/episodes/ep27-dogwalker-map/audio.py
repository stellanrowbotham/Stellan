"""ep27 Dog walker map: bouncy ukulele-ish pluck groove 118 BPM G major, footstep ticks, camera shutter, phone ping at 12:04."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 37.5
T = {"walk": 5.6, "photo": 10.0, "ping": 12.9, "logo": 28.8}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def shutter(): d = .12; return hp(noise(d)) * env_exp(d, 45) * .6
M = Mix(DUR)
for i in range(5): M.add(pop(700 + i * 120), 0.6 + i * .3, .2)                    # excited tail-wag pops
groove(M, 1.0, 28.8, 118, [[67, 71, 74], [64, 67, 71], [60, 64, 67], [62, 66, 69]], gain=.38, swing=.12)
M.add(whoosh(.6), T["walk"], .25)
M.add(shutter(), T["photo"], .5); M.add(shutter(), T["photo"] + .14, .4)
for i, m in enumerate([84, 88]): M.add(bell(note(m), .9), T["ping"] + i * .12, .16)  # phone ping
logo_sting(M, T["logo"], root=67, tail=8)
M.write("audio.wav"); print("ok")
