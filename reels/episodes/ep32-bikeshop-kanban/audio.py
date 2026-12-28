"""ep32 Bike shop kanban: light acoustic-pop groove 104 BPM G major, phone rings, card-slide whooshes, text pings, logo sting.
Voice ran out after 3 lines (ElevenLabs credits), so the second half is on-screen text with a fuller music bed."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'engine'))
from music import *

DUR = 43.0
T = {"calls": [7.4, 9.1, 10.8, 11.9, 12.3, 12.7, 13.1], "check": 18.5, "stuck": 20.3,
     "pilot": 22.9, "repair": 28.3, "ready": 30.8, "customer": 33.4, "logo": 36.0,
     "text": [[22.9, 27.4, "pilot", "So we connected the repair board to texts. When a bike moves, the customer gets an update."],
              [27.8, 33.0, "bike", "Moved to In repair. Text sent. Moved to Ready! Text sent, with pickup hours."],
              [33.4, 35.6, "customer", "Oh! It's ready? On my way!"],
              [36.4, 41.6, "pilot", "Quick poll in the caption: text updates or phone calls? You're still the captain."]]}
json.dump({"dur": DUR, **T}, open("timeline.json", "w"))
M = Mix(DUR)
groove(M, 0.2, 22.6, 104, [[67, 71, 74], [64, 67, 71], [60, 64, 67], [62, 66, 69]], gain=.24, swing=.1)
groove(M, 22.6, 36.0, 104, [[67, 71, 74], [64, 67, 71], [60, 64, 67], [62, 66, 69]], gain=.36, swing=.1)
for i, c in enumerate(T["calls"]): M.add(ring(.45 if i < 3 else .25, 1400 + i * 60), c - .3, .13)
M.add(whoosh(.5), T["check"], .12)
for t in [T["repair"], T["ready"]]:
    M.add(whoosh(.6), t - .3, .25)
    for i, n in enumerate([83, 88]): M.add(bell(note(n), .7), t + .35 + i * .09, .12)
for i, n in enumerate([79, 83, 86, 91]): M.add(bell(note(n), 1.0), T["ready"] + 1.2 + i * .08, .1)
M.add(pop(900), T["customer"], .25)
logo_sting(M, T["logo"], root=67, tail=7)
M.write("audio.wav"); print("ok")
