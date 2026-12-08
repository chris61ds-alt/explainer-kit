"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from cute import Timeline
TL = Timeline(HERE, lead=.05, gaps={"cold": .3, "stakes": .8, "setup": .7, "how": .7, "test": .6, "result": 1.1, "myth": .75, "told": .75,
                                    "but": .65, "blind": .7, "melt": .8, "elo": .75, "now": .9, "why": .9}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "setup", "how", "test", "result", "myth", "told", "but", "blind", "melt", "elo", "now", "why", "end"]
C = {f"S_{k.upper()}": S(k) for k in ORDER}
C.update({f"E_{k.upper()}": E(k) for k in ORDER[:-1]})
C.update(dict(
    NINETY=cue("cold", "ninety"), THIRTY=cue("cold", "thirty."), TALKING=cue("cold", "talked"), LIE=cue("cold", "lie"),
    NUDGED=cue("stakes", "nudged"), WRITE=cue("stakes", "write"), MEET=cue("stakes", "meet"), NOTICE=cue("stakes", "notice"),
    OKC=cue("setup", "OkCupid"), BLOG=cue("setup", "blog"), HUMAN=cue("setup", "human"),
    QUESTIONS=cue("how", "questions"), SCORE=cue("how", "score"), HIGHER=cue("how", "higher"),
    T30=cue("test", "thirty"), T90=cue("test", "ninety"),
    NORMALLY=cue("result", "Normally"), TEN=cue("result", "ten"), FAKE=cue("result", "fake"), SIX=cue("result", "six"),
    MYTH=cue("myth", "myth"), TRUTH2=cue("myth", "truth"), REAL=cue("told", "real"),
    OPPOSITE=cue("but", "opposite"), VANISHED=cue("but", "vanished"),
    SEVEN=cue("blind", "seven"), NOFACES=cue("blind", "faces"), FORTYFOUR=cue("blind", "forty-four"), BACK=cue("blind", "back"),
    T2200=cue("melt", "Twenty-two"), QUIET=cue("melt", "quiet"), LIGHTS=cue("melt", "lights"),
    TINDER=cue("elo", "Tinder"), SECRET=cue("elo", "secret"), CHESS=cue("elo", "chess"), DROPPED=cue("elo", "dropped"),
    Y2017=cue("now", "twenty"), FOUR=cue("now", "four"), ONLINE=cue("now", "online."), FRIENDS=cue("now", "friends."),
    W90=cue("why", "ninety"), NUMBER=cue("why", "number"), REASON=cue("why", "reason"), ROUND=cue("why", "round."),
    TOTAL=TL.total))
_ = C
SHOTS = [("two", 0.0), ("flip", _["NINETY"] - .25), ("talk", _["TALKING"] - .6),
         ("strings", _["S_STAKES"] - .05),
         ("map_nyc", _["S_SETUP"] - .05), ("crowd", _["BLOG"] - .5),
         ("questions", _["S_HOW"] - .05), ("gauge", _["SCORE"] - .25),
         ("swap", _["S_TEST"] - .05),
         ("grid", _["S_RESULT"] - .05), ("grid2", _["FAKE"] - .3),
         ("quote", _["S_MYTH"] - .05), ("reveal", _["S_TOLD"] - .05),
         ("blank", _["S_BUT"] - .05), ("blind", _["S_BLIND"] - .05), ("blind2", _["FORTYFOUR"] - .35), ("photos_back", _["BACK"] - .4),
         ("threads", _["S_MELT"] - .05), ("lights", _["LIGHTS"] - .4),
         ("ladder", _["S_ELO"] - .05), ("chess", _["CHESS"] - .5),
         ("streams", _["S_NOW"] - .05), ("streams2", _["ONLINE"] - .4),
         ("couple", _["S_WHY"] - .05), ("number_sky", _["NUMBER"] - .3)]
C["SHOTS"] = [[n, round(t, 3)] for n, t in SHOTS]
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "three"), exist_ok=True)
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1)
    prev = None
    for n, t in SHOTS:
        if prev: print(f"{prev[0]}={t - prev[1]:.1f}", end="  ")
        prev = (n, t)
    print(prev[0], f"{C['TOTAL'] - prev[1]:.1f}", "TOTAL", round(C["TOTAL"], 2))
