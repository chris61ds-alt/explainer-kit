"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from cute import Timeline
TL = Timeline(HERE, lead=.05, gaps={"cold": .5, "stakes": .6, "question": .7, "germany": .6, "happy": .6, "home": .6, "loan": .6,
                                    "money": 1.0, "caveat": .6, "predict": .6, "status": .8, "why": 1.1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "question", "germany", "happy", "home", "loan", "money", "caveat", "predict", "status", "why", "end"]
C = {f"S_{k.upper()}": S(k) for k in ORDER}
C.update({f"E_{k.upper()}": E(k) for k in ORDER[:-1]})
C.update(dict(
    HAPPIERW=cue("cold", "happiness rises"), RISES=cue("cold", "rises"), KEYS=cue("cold", "keys"), BACK=cue("cold", "back where"),
    GERMAN=cue("stakes", "one curve"), STRANGER=cue("stakes", "your loan"),
    DREAM=cue("question", "dream"), LIFEW=cue("question", "your life"), HOMEW=cue("question", "your home"), MONEYW=cue("question", "your money"),
    ODD=cue("germany", "odd one"), ONLY=cue("germany", "only eu"), N53=cue("germany", "fifty-three"),
    CLIMB=cue("happy", "climbing"), ADAPT=cue("happy", "adapting"), NOGAIN=cue("happy", "no significant"),
    STAYED=cue("home", "stayed up"), ITSELF=cue("home", "itself"), FIVE=cue("home", "five years"),
    CATCH=cue("loan", "catch"), MORTGAGE=cue("loan", "with a mortgage"), WITHOUT=cue("loan", "without debt"), DEBTFREE=cue("loan", "debt-free"),
    LOUDER=cue("money", "louder"), RENTER=cue("money", "renter"), K18=cue("money", "eighteen"), MORTG=cue("money", "owners with"), K380=cue("money", "three hundred"),
    CAREFUL=cue("caveat", "careful"), RICHER=cue("caveat", "richer"), GAP=cue("caveat", "that gap"),
    GUESS=cue("predict", "guess wrong"), FIVEY=cue("predict", "five years"), OVER=cue("predict", "overestimated"), STATUS=cue("predict", "status"),
    BRITISH=cue("status", "british"), VALUED=cue("status", "valued"), RENTWORSE=cue("status", "renters felt"), NEIGH=cue("status", "neighbours"),
    WHOLE=cue("why", "whole curve"), HOMEF=cue("why", "feel about"), WEALTH=cue("why", "wealth"), LOANW=cue("why", "the loan"), KEYSW=cue("why", "keys you"),
    TOTAL=TL.total))
_ = C
SHOTS = [("sketch", 0.0), ("rise", _["KEYS"] - .5), ("back", _["BACK"] - .7),
         ("solid", _["S_STAKES"] - .05),
         ("three", _["S_QUESTION"] - .05), ("three2", _["LIFEW"] - .4),
         ("map_eu", _["S_GERMANY"] - .05), ("tenants", _["ONLY"] + .6),
         ("study", _["S_HAPPY"] - .05), ("adapt", _["ADAPT"] - .6),
         ("home", _["S_HOME"] - .05), ("five", _["FIVE"] - 1.2),
         ("loan", _["S_LOAN"] - .05), ("debtfree", _["DEBTFREE"] - 1.4),
         ("wealth", _["S_MONEY"] - .05), ("wealth2", _["MORTG"] - .6),
         ("headstart", _["S_CAVEAT"] - .05), ("headstart2", _["GAP"] - 1.6),
         ("predict", _["S_PREDICT"] - .05), ("status_seek", _["OVER"] - .5),
         ("neighbours", _["S_STATUS"] - .05), ("renters", _["RENTWORSE"] - .5),
         ("whyhouse", _["S_WHY"] - .05), ("loan_keys", _["WEALTH"] - .3), ("final", _["LOANW"] - .5)]
C["SHOTS"] = [[n, round(t, 3)] for n, t in SHOTS]
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "three"), exist_ok=True)
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1)
    prev = None
    for n, t in SHOTS:
        if prev: print(f"{prev[0]}={t - prev[1]:.1f}", end="  ")
        prev = (n, t)
    print(prev[0], f"{C['TOTAL'] - prev[1]:.1f}", "TOTAL", round(C["TOTAL"], 2))
