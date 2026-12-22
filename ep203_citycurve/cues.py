"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from cute import Timeline
TL = Timeline(HERE, lead=.05, gaps={"cold": .5, "stakes": .6, "question": .7, "happy": .6, "money": .6, "commute": 1.0, "paradox": .6,
                                    "noise": .6, "health": .6, "myth": .8, "why": 1.1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "question", "happy", "money", "commute", "paradox", "noise", "health", "myth", "why", "end"]
C = {f"S_{k.upper()}": S(k) for k in ORDER}
C.update({f"E_{k.upper()}": E(k) for k in ORDER[:-1]})
C.update(dict(
    BETTER=cue("cold", "an hour"), CURVE=cue("cold", "forty"), OTHER=cue("cold", "satisfied"), DOESNT0=cue("cold", "who doesn't"),
    PAYS=cue("stakes", "does pay"), INCOMES=cue("stakes", "almost every"), WHYS=cue("stakes", "so why"),
    HAPPYW=cue("question", "happiness"), MONEYW=cue("question", "money"), HEALTHW=cue("question", "health"), HOURW=cue("question", "the hour"),
    USUALLY=cue("happy", "usually"), RICH=cue("happy", "richest"), NEGATIVE=cue("happy", "flips"),
    NW=cue("money", "north-western"), SATIS=cue("money", "satisfied"), HOUSING=cue("money", "housing"),
    HOUR=cue("commute", "back to"), FORTY=cue("commute", "forty"), DOESNT=cue("commute", "systematically"),
    PARADOXW=cue("paradox", "paradox"), LONGER=cue("paradox", "longer trip"), ANYWAY=cue("paradox", "make up"),
    FOUR=cue("noise", "one in four"), TEN=cue("noise", "one in ten"),
    HIGHER=cue("health", "or higher"), EAST=cue("health", "the east"), LAG=cue("health", "lag"),
    LONELYC=cue("myth", "lonely city"), N89=cue("myth", "eighty-nine"), N87=cue("myth", "eighty-seven"),
    STRAIGHT=cue("why", "straight"), RENTW=cue("why", "rent"), TRAIN=cue("why", "train"), HOURS=cue("why", "your hours"), EARN=cue("why", "earn"),
    TOTAL=TL.total))
_ = C
SHOTS = [("hk1", 0.0), ("hk2", _["CURVE"] - .5),
         ("pay", _["S_STAKES"] - .05), ("whynot", _["WHYS"] - 1.2),
         ("four", _["S_QUESTION"] - .05), ("four2", _["HEALTHW"] - .4),
         ("happy", _["S_HAPPY"] - .05), ("happyrich", cue("happy", "poorer") - .3), ("happyend", _["RICH"] - .3),
         ("map_eu", _["S_MONEY"] - .05), ("money", _["SATIS"] - 1.0), ("rent", _["HOUSING"] - .6),
         ("commute", _["S_COMMUTE"] - .05), ("pay40", _["DOESNT"] - 1.0),
         ("paradox", _["S_PARADOX"] - .05), ("paradox2", _["LONGER"] - .2),
         ("noise", _["S_NOISE"] - .05), ("noise2", _["FOUR"] + 1.2),
         ("health", _["S_HEALTH"] - .05), ("health2", _["HIGHER"] - 1.4), ("east", _["EAST"] - .5),
         ("myth", _["S_MYTH"] - .05), ("myth1", _["S_MYTH"] + 3.0), ("myth2", _["N89"] - .5),
         ("why", _["S_WHY"] - .05), ("vanish", _["RENTW"] - .8), ("hours", _["HOURS"] - .9)]
C["SHOTS"] = [[n, round(t, 3)] for n, t in SHOTS]
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "three"), exist_ok=True)
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1)
    prev = None
    for n, t in SHOTS:
        if prev: print(f"{prev[0]}={t - prev[1]:.1f}", end="  ")
        prev = (n, t)
    print(prev[0], f"{C['TOTAL'] - prev[1]:.1f}", "TOTAL", round(C["TOTAL"], 2))
