"""ep33 Music teacher comic: bouncy 96 BPM D major pizzicato groove, tick-tock villain clicks, comic BAM/KAPOW hits, recital applause, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 43.6
T = {"p": [0.0, 4.0, 12.6, 17.3, 20.6, 27.0, 29.8],
     "missed": 8.9, "noslot": 10.1, "bam": 19.0, "slots": 24.2, "tap": 25.6, "booked": 26.5,
     "kapow": 27.6, "madeup": 33.5, "notes": 35.0, "logo": 36.4}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
M = Mix(DUR)
M.add(impact(1.5), 0.05, .3)
groove(M, 0.1, T["p"][1], 96, [[62, 66, 69], [59, 62, 66]], gain=.24, drums=False)
# villain: minor, sparse, with tick-tock
groove(M, T["p"][1], T["p"][3], 96, [[62, 65, 69], [58, 62, 65], [55, 58, 62], [57, 61, 64]], gain=.2, drums=False, arp=False)
for i in range(int((T["p"][3] - T["p"][1]) / .625)):
    t = T["p"][1] + .2 + i * .625; M.add(blip(1600 if i % 2 == 0 else 1100, .05), t, .18, pan=-.3 if i % 2 == 0 else .3)
for t in [T["missed"], T["noslot"]]: M.add(impact(1.2), t, .3)
# hero onward: major, full
groove(M, T["p"][3], T["logo"] - .2, 96, [[62, 66, 69], [67, 71, 74], [59, 62, 66], [69, 73, 76]], gain=.26)
for t in T["p"][1:]: M.add(whoosh(.5), t - .2, .2)
M.add(riser(1.3), T["bam"] - 1.3, .2); M.add(impact(2.0), T["bam"], .45)
for i, t in enumerate([T["slots"], T["slots"] + .25, T["slots"] + .5]): M.add(pop(900 + 120 * i), t, .22)
M.add(pop(1300), T["tap"], .3)
for i, n in enumerate([74, 78, 81, 86]): M.add(bell(note(n), .9), T["booked"] + i * .07, .1)
M.add(impact(2.2), T["kapow"], .5); M.add(ring(.4, 900), T["kapow"] + .1, .1)
for i, n in enumerate([74, 76, 78, 81, 83, 86]): M.add(bell(note(n), 1.0), T["notes"] - 1.2 + i * .18, .09)
M.add(crowd(3.0), T["notes"], .2)
logo_sting(M, T["logo"], root=62, tail=7)
M.write("audio.wav"); print("ok")
