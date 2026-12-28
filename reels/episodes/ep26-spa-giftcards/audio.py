"""ep26 Spa gift cards: epic-trailer drums into a chiptune XP bed, 96 BPM D minor, coin blips on +XP, level-up fanfare."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 38.0
T = {"owner": 19.0, "levelup": 17.9, "logo": 29.6}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
M = Mix(DUR)
for x in [0.5, 1.7, 2.8, 4.0]: M.add(impact(), x, .45)                       # trailer hits on each phrase
M.add(riser(2.2), 3.9, .25)
groove(M, 6.1, 29.6, 96, [[62, 65, 69], [58, 62, 65], [60, 64, 67], [57, 61, 64]], gain=.38, arp=True)
for x in [9.1, 12.7]:                                                         # "+50 XP" coin blips
    for i, m in enumerate([83, 88]): M.add(blip(note(m)), x + i * .08, .3)
for i, m in enumerate([74, 78, 81, 86]): M.add(bell(note(m), 1.2), T["levelup"] + i * .1, .14)   # level-up fanfare
M.add(pop(), T["levelup"] + .4, .3)
logo_sting(M, T["logo"], root=62, tail=8)
M.write("audio.wav"); print("ok")
