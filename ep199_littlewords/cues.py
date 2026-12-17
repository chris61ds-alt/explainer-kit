"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from cute import Timeline
TL = Timeline(HERE, lead=.05, gaps={"cold": .3, "stakes": .65, "glue": .55, "brain": .6, "speed": .55, "match": 1.0, "chats": .55,
                                    "later": .65, "poets": .6, "freud": .65, "but": .6, "so": .7, "why": .9}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "glue", "brain", "speed", "match", "chats", "later", "poets", "freud", "but", "so", "why", "end"]
C = {f"S_{k.upper()}": S(k) for k in ORDER}
C.update({f"E_{k.upper()}": E(k) for k in ORDER[:-1]})
C.update(dict(
    LOVE=cue("cold", "'love'"), SORRY=cue("cold", "'sorry'."), TINY=cue("cold", "tiny"), THE=cue("cold", "'the',"), A=cue("cold", "'a'"), I=cue("cold", "'I'."),
    SECONDS=cue("stakes", "seconds"), HEAR=cue("stakes", "hear"), OBSERVERS=cue("stakes", "observers"),
    FUNCTION=cue("glue", "function"), FIVEHUNDRED=cue("glue", "five"), HALF=cue("glue", "half"),
    B_I=cue("brain", "'I',"), B_YOU=cue("brain", "'you',"), B_THE=cue("brain", "'the',"), B_BUT=cue("brain", "'but',"), B_ABOUT=cue("brain", "'about'."),
    FIFTH=cue("brain", "fifth"),
    FORTY=cue("speed", "forty"), FOURMIN=cue("speed", "four"), PROGRAM=cue("speed", "program"), IGNORED=cue("speed", "ignored"), GLUEW=cue("speed", "glue"),
    MATCHED=cue("match", "matched,"), ONETHREE=cue("match", "three"), DIDNT=cue("match", "didn't,"), ONETEN=cue("match", "ten."), PREDICTED=cue("match", "predicted"),
    EIGHTYSIX=cue("chats", "eighty-six"), TENDAYS=cue("chats", "ten"),
    MONTHS=cue("later", "months"), FOUR=cue("later", "four"), HALFL=cue("later", "half."),
    PLATH=cue("poets", "Sylvia"), DRIFTED=cue("poets", "drifted"), END_P=cue("poets", "end."),
    FREUD=cue("freud", "Freud"), LETTERS=cue("freud", "letters,"), ADMIRATION=cue("freud", "admiration"), CONTEMPT=cue("freud", "contempt,"),
    FIGHT=cue("but", "fight"), MATCHT=cue("but", "too,"),
    ATTENTION=cue("so", "attention:"), FOLLOW=cue("so", "follow"),
    EFFORTLESS=cue("why", "effortless,"), BIG=cue("why", "big"), TINY2=cue("why", "tiny"), LISTENING=cue("why", "listening."), ARGUE=cue("why", "argue."),
    TOTAL=TL.total))
_ = C
SHOTS = [("bubbles", 0.0), ("tinyw", _["TINY"] - .3),
         ("seconds", _["S_STAKES"] - .05), ("unheard", _["HEAR"] - .4),
         ("pile", _["S_GLUE"] - .05), ("pile2", _["HALF"] - .7),
         ("brain", _["S_BRAIN"] - .05), ("brain2", _["FIFTH"] - .7),
         ("map_nw", _["S_SPEED"] - .05), ("date", _["FOURMIN"] - .3), ("date2", _["PROGRAM"] - .3),
         ("pairs_hi", _["S_MATCH"] - .05), ("pairs_lo", _["DIDNT"] - .3), ("predict", _["PREDICTED"] - .3),
         ("chats", _["S_CHATS"] - .05),
         ("months", _["S_LATER"] - .05), ("months2", _["FOUR"] + .5),
         ("poems", _["S_POETS"] - .05), ("poems2", _["DRIFTED"] - .5),
         ("letters", _["S_FREUD"] - .05), ("letters2", _["ADMIRATION"] - .4),
         ("fight", _["S_BUT"] - .05),
         ("listen", _["S_SO"] - .05),
         ("stream", _["S_WHY"] - .05), ("pullback", _["TINY2"] - .5)]
C["SHOTS"] = [[n, round(t, 3)] for n, t in SHOTS]
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "three"), exist_ok=True)
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1)
    prev = None
    for n, t in SHOTS:
        if prev: print(f"{prev[0]}={t - prev[1]:.1f}", end="  ")
        prev = (n, t)
    print(prev[0], f"{C['TOTAL'] - prev[1]:.1f}", "TOTAL", round(C["TOTAL"], 2))
