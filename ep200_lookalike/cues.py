"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from cute import Timeline
TL = Timeline(HERE, lead=.05, gaps={"cold": .4, "stakes": .9, "idea": .85, "judges": .85, "theory": .85, "tenet": .85, "but": .9, "redo": .85,
                                    "judged": .85, "result": 1.2, "start": .9, "others": .9, "why": 1.1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "idea", "judges", "theory", "tenet", "but", "redo", "judged", "result", "start", "others", "why", "end"]
C = {f"S_{k.upper()}": S(k) for k in ORDER}
C.update({f"E_{k.upper()}": E(k) for k in ORDER[:-1]})
C.update(dict(
    GROWN=cue("cold", "grow"), PARENTS=cue("cold", "parents."), COMPUTER=cue("cold", "computer"), N517=cue("cold", "five"), HAVENT=cue("cold", "stranger."),
    FELL=cue("stakes", "fell"),
    Y1987=cue("idea", "nineteen"), ZAJONC=cue("idea", "Zajonc,"), WEDDING=cue("idea", "wedding"), LATER25=cue("idea", "later."),
    STRANGERS=cue("judges", "Strangers"), ALIKE=cue("judges", "alike"), HAPPIER=cue("judges", "happier"), RESEMB=cue("judges", "resemblance."),
    MIRROR=cue("theory", "mirroring"), CARVE=cue("theory", "carve"), LINES=cue("theory", "lines"),
    STORIES=cue("tenet", "stories,"), THIRTY=cue("tenet", "thirty"),
    TWELVE=cue("but", "twelve"), TINYS=cue("but", "tiny"), NOBODY=cue("but", "nobody"),
    STANFORD=cue("redo", "Stanford"), R517=cue("redo", "five"), NEAR=cue("redo", "near"), YEARS6969=cue("redo", "sixty-nine"),
    HUMAN=cue("judged", "Human"), ALGO=cue("judged", "algorithm"), SURE=cue("judged", "sure"),
    DIDNT=cue("result", "didn't."), DECADES=cue("result", "decades"), NOMORE=cue("result", "more"), LITTLE=cue("result", "little."),
    ALREADY=cue("start", "already"),
    PERSONALITY=cue("others", "Personality,"), VALUES=cue("others", "values,"), INTEL=cue("others", "intelligence,"), WELL=cue("others", "well-being:"), STAY=cue("others", "stay"),
    PHOTO=cue("why", "photo"), DAYONE=cue("why", "day"), STRANGER=cue("why", "stranger"), FAMILIAR=cue("why", "familiar"),
    TOTAL=TL.total))
_ = C
SHOTS = [("old_pair", 0.0), ("scan", _["COMPUTER"] - .3),
         ("you", _["S_STAKES"] - .05),
         ("map_mich", _["S_IDEA"] - .05), ("zajonc", _["ZAJONC"] - .3), ("frames", _["WEDDING"] - .4),
         ("raters", _["S_JUDGES"] - .05), ("happy", _["HAPPIER"] - .35),
         ("mirror", _["S_THEORY"] - .05), ("carve", _["CARVE"] - .4),
         ("retold", _["S_TENET"] - .05),
         ("twelve", _["S_BUT"] - .05), ("never", _["NOBODY"] - .35),
         ("map_stan", _["S_REDO"] - .05), ("grid517", _["R517"] - .4), ("pairs", _["NEAR"] - .3),
         ("algo", _["S_JUDGED"] - .05), ("sure", _["SURE"] - .4),
         ("flat", _["S_RESULT"] - .05), ("flat2", _["NOMORE"] - .4),
         ("young", _["S_START"] - .05),
         ("traits", _["S_OTHERS"] - .05), ("traits2", _["WELL"] + .2),
         ("photo", _["S_WHY"] - .05), ("familiar", _["STRANGER"] - .4)]
C["SHOTS"] = [[n, round(t, 3)] for n, t in SHOTS]
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "three"), exist_ok=True)
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1)
    prev = None
    for n, t in SHOTS:
        if prev: print(f"{prev[0]}={t - prev[1]:.1f}", end="  ")
        prev = (n, t)
    print(prev[0], f"{C['TOTAL'] - prev[1]:.1f}", "TOTAL", round(C["TOTAL"], 2))
