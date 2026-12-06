"""ep22 Awkward money texts: workshop folk-rock 100 BPM G major, typing/deleting clicks, stamps, receipt printer."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 41.0
T = {"type": 7.0, "myth": 15.4, "fact": 19.0, "print": 22.6, "lines": [23.4, 24.6, 25.8], "happy": 27.0, "logo": 32.6}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
def click(): d = .03; return hp(noise(d)) * env_exp(d, 200) * .6
def stamp(): d = .35; return (lowpass(noise(d), .3) * env_exp(d, 25) + np.sin(2*np.pi*70*tt(d)) * env_exp(d, 12)) * .8
M = Mix(DUR)
groove(M, 0.3, 14.8, 100, [[67, 71, 74], [60, 64, 67], [62, 66, 69], [67, 71, 74]], gain=.35, drums=False)
for k in range(40): M.add(click(), T["type"] + k * .19, .2, .3)
M.add(stamp(), T["myth"], .5); M.add(stamp(), T["fact"], .5)
groove(M, 15.2, 32.6, 100, [[67, 71, 74], [64, 67, 71], [60, 64, 67], [62, 66, 69]], gain=.45)
t = T["print"]
while t < 26.8: M.add(hp(noise(.04)) * env_exp(.04, 60) * .5, t, .18, -.2); t += .07
for x in T["lines"]: M.add(blip(1400, .1), x, .2)
M.add(bell(note(83), 1.4), T["happy"] + .3, .12)
logo_sting(M, T["logo"], root=67, tail=8.4)
M.write("audio.wav"); print("ok")
