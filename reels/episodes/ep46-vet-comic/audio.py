"""ep46 Vet comic: 84 BPM G major sly pizzicato-ish groove, page-flip whooshes per panel, phone pings, booked stamp, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 40.4
T = {"p1": 0.3, "p1b": 7.1, "p2": 11.2, "remind": 13.3, "link": 15.2, "traitor": 16.6, "bot": 17.8, "steps": [18.0, 21.7, 23.6],
     "booked": 25.9, "p3": 28.5, "betrayed": 30.1, "logo": 33.0}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
G_, Em, C_, D_ = [55, 59, 62], [52, 55, 59], [48, 52, 55], [50, 54, 57]
M = Mix(DUR)
groove(M, 0.3, T["logo"] - .2, 84, [G_, Em, C_, D_], gain=.16)
for t in [T["p1"], T["p1b"], T["p2"], T["bot"], T["p3"]]: M.add(whoosh(.45), max(0, t - .2), .18)
M.add(pop(800), T["remind"], .25); M.add(pop(900), T["link"], .25)
M.add(blip(note(50), .2), T["traitor"], .15)
for i, t in enumerate(T["steps"]): M.add(bell(note(79 + 2 * i), .5), t, .13)
M.add(impact(), T["booked"], .3); M.add(bell(note(86), .8), T["booked"], .14)
M.add(blip(note(45), .4), T["betrayed"], .14)
logo_sting(M, T["logo"], root=55, tail=7)
M.write("audio.wav"); print("ok")
