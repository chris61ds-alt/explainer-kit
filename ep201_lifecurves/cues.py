"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from cute import Timeline
TL = Timeline(HERE, lead=.05, gaps={"cold": .5, "stakes": .6, "question": .7, "kids": .6, "second": .6, "country": .7, "money": 1.0,
                                    "longer": .7, "couple": .6, "friend": .6, "single": .7, "myth": .8, "why": 1.1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "question", "kids", "second", "country", "money", "longer", "couple", "friend", "single", "myth", "why", "end"]
C = {f"S_{k.upper()}": S(k) for k in ORDER}
C.update({f"E_{k.upper()}": E(k) for k in ORDER[:-1]})
C.update(dict(
    SMILE=cue("cold", "smile:"), CHANGED=cue("cold", "flipped."), HIGH=cue("cold", "high"), F47=cue("cold", "forty-seven."),
    Y2025=cue("stakes", "twenty"), GONE=cue("stakes", "gone."), YOUNG=cue("stakes", "young,"), TOP=cue("stakes", "bottom."),
    BENDS=cue("question", "bends"), KIDSQ=cue("question", "Kids"), PARTNER=cue("question", "partner"), FOUR=cue("question", "four."),
    BIRTH=cue("kids", "birth,"), SLID=cue("kids", "slid"), BEFORE=cue("kids", "before."),
    SECOND=cue("second", "second"), HALF=cue("second", "half"), THIRD=cue("second", "third,"),
    DEPENDS=cue("country", "depends"), N22=cue("country", "twenty-two"), VANISHED=cue("country", "vanished"), LEAVE=cue("country", "leave"),
    GERMANY=cue("money", "Germany,"), SIXTY=cue("money", "sixty"), FATHER=cue("money", "father's"),
    TURNS=cue("longer", "turns:"), SWEDEN=cue("longer", "Sweden,"), TWOYRS=cue("longer", "two"), AGE60=cue("longer", "sixty."),
    MARRIED=cue("couple", "Married"), HONEY=cue("couple", "honeymoon."), LASTS=cue("couple", "lasts"),
    TWICE=cue("friend", "twice"), BESTF=cue("friend", "best"), DIP=cue("friend", "dip"),
    NEVER=cue("single", "Never-married"), EARLIER=cue("single", "earlier"), QUARTER=cue("single", "quarter"),
    BEWARE=cue("myth", "beware"), Y2019=cue("myth", "twenty"), HAPPIEST=cue("myth", "happiest"), MISREAD=cue("myth", "misread"),
    NOLIFE=cue("why", "no"), KIDSCOST=cue("why", "Kids"), FRIENDW=cue("why", "friend"), BOX=cue("why", "box"), INSIDE=cue("why", "inside"),
    TOTAL=TL.total))
_ = C
SHOTS = [("smile", 0.0), ("low47", _["F47"] - .4),
         ("gone", _["S_STAKES"] - .05), ("young", _["YOUNG"] - .35),
         ("four", _["S_QUESTION"] - .05), ("four2", _["PARTNER"] - .3),
         ("birth", _["S_KIDS"] - .05), ("slid", _["SLID"] - .35),
         ("second", _["S_SECOND"] - .05),
         ("map_world", _["S_COUNTRY"] - .05), ("policy", _["VANISHED"] - .6),
         ("money", _["S_MONEY"] - .05), ("money61", _["SIXTY"] - .4), ("money2", _["FATHER"] - .4),
         ("longer", _["S_LONGER"] - .05), ("longer2", _["TWOYRS"] - .4),
         ("couple", _["S_COUPLE"] - .05), ("married", _["HONEY"] - .5), ("old", _["LASTS"] - .35),
         ("friend", _["S_FRIEND"] - .05), ("dip", _["DIP"] - .6),
         ("single", _["S_SINGLE"] - .05), ("risk", _["QUARTER"] - .5),
         ("headline", _["S_MYTH"] - .05), ("claim", _["HAPPIEST"] - .8), ("misread", _["MISREAD"] - .6),
         ("all", _["S_WHY"] - .05), ("all2", _["FRIENDW"] - .6), ("inside", _["BOX"] - .5)]
C["SHOTS"] = [[n, round(t, 3)] for n, t in SHOTS]
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "three"), exist_ok=True)
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1)
    prev = None
    for n, t in SHOTS:
        if prev: print(f"{prev[0]}={t - prev[1]:.1f}", end="  ")
        prev = (n, t)
    print(prev[0], f"{C['TOTAL'] - prev[1]:.1f}", "TOTAL", round(C["TOTAL"], 2))
