"""ep34 Moving company: robot assembles a truck from 3 photos. Funky 116 BPM E minor -> G groove, shutter clicks, metal clanks per truck piece, list pops, logo sting."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 41.4
T = {"flash": [0.1, 1.55, 1.8, 2.05], "hookout": 3.9, "c1": 4.3, "c2": 5.9, "bot": 8.6, "frames": [10.9, 11.7, 12.5],
     "shots": [13.7, 16.65, 18.98],
     "items": [14.64, 15.2, 15.68, 17.6, 18.08, 20.0],
     "boxes": [20.0, 20.9, 21.6, 22.3],
     "pieces": [14.64, 15.68, 17.6, 20.0, 21.6],
     "est": 23.4, "truck": 25.4, "sent": 26.5, "pj": 28.9, "logo": 33.0}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def shutter(): d = .09; return hp(noise(d)) * env_exp(d, 50) * .6
def clank(): d = .5; t = tt(d); return (np.sin(2*np.pi*310*t) + .6*np.sin(2*np.pi*847*t) + .4*np.sin(2*np.pi*1290*t)) * env_exp(d, 9) * .5
M = Mix(DUR)
for t in T["flash"]: M.add(shutter(), t, .5)
M.add(impact(1.6), 0.1, .3)
groove(M, 0.2, T["est"], 116, [[64, 67, 71], [60, 64, 67], [62, 66, 69], [59, 62, 66]], gain=.24, swing=.1)
groove(M, T["est"], T["logo"] - .2, 116, [[67, 71, 74], [64, 67, 71], [60, 64, 67], [62, 66, 69]], gain=.26, swing=.1)
for t in [T["c1"], T["c2"], T["bot"]] + T["frames"]: M.add(pop(1000), t, .2)
for t in T["shots"]: M.add(shutter(), t, .45)
for i, t in enumerate(T["items"] + T["boxes"][1:]): M.add(pop(800 + 60 * i), t + .05, .18)
for t in T["pieces"]: M.add(clank(), t + .4, .35); M.add(impact(.6), t + .4, .15)
M.add(whoosh(.6), T["est"] - .3, .22); M.add(whoosh(.6), T["pj"] - .3, .22)
for i, n in enumerate([76, 79, 83]): M.add(bell(note(n), .9), T["sent"] + i * .08, .1)
M.add(blip(note(88), .12), T["truck"], .2)
logo_sting(M, T["logo"], root=67, tail=8)
M.write("audio.wav"); print("ok")
