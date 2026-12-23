"""ep40 Food truck DM: 112 BPM A major street-food groove, DM pings pile up, bot clears them, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 35.6
T = {"dms": [0.5, 1.4, 2.2, 3.0, 3.7, 4.4, 5.1, 5.8, 6.5, 7.2, 7.9, 8.6], "bot": 9.9, "story": 11.6,
     "replies": [13.6, 14.1, 14.6, 15.1, 15.6, 16.1], "chat": 17.6, "chat_r": 18.0, "chat_c": 19.6,
     "line": 21.8, "people": [22.3, 22.8, 23.3, 23.8, 24.3, 24.8, 25.3], "untouched": 25.0, "logo": 27.6}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
A_, D_, E_, Fm = [69, 73, 76], [62, 66, 69], [64, 68, 71], [66, 69, 73]
M = Mix(DUR)
groove(M, 0.0, T["bot"] - .3, 112, [A_, Fm, D_, E_], gain=.14, drums=False)
groove(M, T["bot"], T["logo"] - .2, 112, [A_, Fm, D_, E_], gain=.2)
for i, t in enumerate(T["dms"]): M.add(blip(note(84 + (i % 3) * 3), .08), t, .14 + .01 * i)
M.add(riser(1.0), T["bot"] - 1.0, .2); M.add(impact(), T["bot"], .3)
M.add(whoosh(.5), T["story"] - .2, .2); M.add(bell(note(88), .8), T["story"], .15)
for i, t in enumerate(T["replies"]): M.add(pop(700 + 60 * i), t, .22)
M.add(pop(900), T["chat_r"], .25); M.add(pop(800), T["chat_c"], .25)
for t in T["people"]: M.add(blip(note(76), .06), t, .1)
M.add(bell(note(93), 1.0), T["untouched"], .15)
logo_sting(M, T["logo"], root=69, tail=7)
M.write("audio.wav"); print("ok")
