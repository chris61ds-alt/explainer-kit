"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from cute import Timeline
TL = Timeline(HERE, lead=.05, gaps={"cold": .5, "stakes": .6, "question": .7, "contacts": .6, "gender": .6, "lonely": .7, "filter": .5,
                                    "enough": .6, "health": 1.0, "hours": .7, "myth": .8, "why": 1.1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "question", "contacts", "gender", "lonely", "filter", "enough", "health", "hours", "myth", "why", "end"]
C = {f"S_{k.upper()}": S(k) for k in ORDER}
C.update({f"E_{k.upper()}": E(k) for k in ORDER[:-1]})
C.update(dict(
    PEAKS=cue("cold", "peaks"), T25=cue("cold", "twenty-five"), AFTER0=cue("cold", "after that"), EVER=cue("cold", "shrinks"), REST=cue("cold", "rest of"),
    STRANGE=cue("stakes", "strange"), SHRINK=cue("stakes", "shrinks"), SATIS=cue("stakes", "satisfied"),
    LOSS=cue("question", "a loss"), FILTER=cue("question", "filter"), DRAW=cue("question", "draw"),
    MILLION=cue("contacts", "three point two"), CLIMB=cue("contacts", "climbed"), FELL45=cue("contacts", "fell until"), HELD=cue("contacts", "held"), AGAIN=cue("contacts", "fell again"),
    MEN=cue("gender", "men called"), FLIP=cue("gender", "flipped"),
    UCURVE=cue("lonely", "different curve"), NINE=cue("lonely", "nine"), HIGHEST=cue("lonely", "highest"), MIDLIFE=cue("lonely", "midlife"),
    EDGE=cue("filter", "edge"), CASUAL=cue("filter", "casual"), CLOSE=cue("filter", "close friends"),
    RIGHTSIZE=cue("enough", "right size"), BIGGER=cue("enough", "bigger"),
    FEW=cue("health", "few who stay"), N148=cue("health", "one hundred"), FIFTY=cue("health", "fifty percent"),
    H50=cue("hours", "fifty hours"), H90=cue("hours", "ninety"), H200=cue("hours", "two hundred"), WORK=cue("hours", "working"),
    BIRTHDAY=cue("myth", "birthday"), MYTHW=cue("myth", "myth"), GOESDOWN=cue("myth", "goes down"),
    WILLSHRINK=cue("why", "will shrink"), FILTERW=cue("why", "filter working"), HOWMANY=cue("why", "how many"), HOURS200=cue("why", "two hundred hours"), STAY=cue("why", "few who stay"),
    TOTAL=TL.total))
_ = C
SHOTS = [("crowd", 0.0), ("fade", _["AFTER0"] - .3),
         ("shrink", _["S_STAKES"] - .05), ("satis", _["SATIS"] - .6),
         ("lossfilter", _["S_QUESTION"] - .05),
         ("contacts", _["S_CONTACTS"] - .05), ("contacts45", _["FELL45"] - .5),
         ("gender", _["S_GENDER"] - .05),
         ("map_world", _["S_LONELY"] - .05), ("lonely", _["NINE"] + 1.2),
         ("edge", _["S_FILTER"] - .05), ("closestay", _["CLOSE"] - .7),
         ("enough", _["S_ENOUGH"] - .05), ("bigger", _["BIGGER"] - .6),
         ("survive", _["S_HEALTH"] - .05), ("survive50", _["FIFTY"] - .6),
         ("hours", _["S_HOURS"] - .05), ("hours200", _["H200"] - .6), ("work", _["WORK"] - .4),
         ("myth", _["S_MYTH"] - .05), ("mythdown", _["GOESDOWN"] - 1.0),
         ("why", _["S_WHY"] - .05), ("why2", _["HOWMANY"] - .5), ("stay", _["HOURS200"] - .4)]
C["SHOTS"] = [[n, round(t, 3)] for n, t in SHOTS]
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "three"), exist_ok=True)
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1)
    prev = None
    for n, t in SHOTS:
        if prev: print(f"{prev[0]}={t - prev[1]:.1f}", end="  ")
        prev = (n, t)
    print(prev[0], f"{C['TOTAL'] - prev[1]:.1f}", "TOTAL", round(C["TOTAL"], 2))
