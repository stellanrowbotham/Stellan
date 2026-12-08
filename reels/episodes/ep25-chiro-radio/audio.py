"""ep25 Your Day FM: morning-radio jingle and bed, 112 BPM C major, part-snap clanks, rundown chime."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 35.5
T = {"card": 17.6, "owner": 15.0, "logo": 27.4}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def clank(): d = .25; return (np.sin(2*np.pi*620*tt(d)) + .6*np.sin(2*np.pi*930*tt(d))) * env_exp(d, 18) * .5
M = Mix(DUR)
for i, m in enumerate([72, 76, 79, 84]): M.add(bell(note(m), 1.0), 0.15 + i * .12, .1)   # radio jingle
groove(M, 0.4, 27.4, 112, [[60, 64, 67], [65, 69, 72], [67, 71, 74], [60, 64, 67]], gain=.42)
for x in [7.6, 9.6, 10.6, 13.7]: M.add(clank(), x + .6, .35); M.add(whoosh(.5), x, .2)
M.add(bell(note(88), 1.4), T["card"], .12)
logo_sting(M, T["logo"], root=60, tail=8)
M.write("audio.wav"); print("ok")
