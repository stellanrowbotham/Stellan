"""ep21 POV: your DMs at 11 PM: dreamy late-night lo-fi 78 BPM F major, DM pings, booked chimes, lights-out."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 34.0
DMS = [round(1.8 + i * 0.75, 2) for i in range(8)]
BOT = [round(7.9 + i * 0.4, 2) for i in range(8)]
T = {"dms": DMS, "bot": BOT, "zoom": 11.4, "lights": 15.9, "cal": 18.2, "slots": [19.4, 20.4, 21.4, 22.4, 23.2], "logo": 25.4}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
M = Mix(DUR)
groove(M, 0.3, 25.4, 78, [[65, 69, 72], [62, 65, 69], [58, 62, 65], [60, 64, 67]], gain=.38, swing=.5, drums=True)
for i, d in enumerate(DMS): M.add(pop(1100 + 60 * i), d, .28, -.3 if i % 2 else .3)
for b in BOT: M.add(blip(1500, .1), b, .18)
M.add(bell(note(84), 1.4), T["zoom"] + .2, .12)
M.add(fade(lowpass(noise(1.2), .03), .05, .8), T["lights"], .25)
for s in T["slots"]: M.add(bell(note(81 + 2 * (T["slots"].index(s) % 3)), 1.0), s, .07)
logo_sting(M, T["logo"], root=65, tail=8.5)
M.write("audio.wav"); print("ok")
