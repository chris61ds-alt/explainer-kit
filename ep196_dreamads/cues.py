"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from cute import Timeline
TL = Timeline(HERE, lead=.05, gaps={"cold": .2, "stakes": .6, "recap": .45, "glove": .45, "gate": .3, "creative": .35, "app": .45,
                                    "so": .35, "ad": .85, "result": .4, "letter": .45, "band": .45, "how": .3, "proof": .3,
                                    "why": .6}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "recap", "glove", "gate", "creative", "app", "so", "ad", "result", "letter", "band", "how", "proof", "why", "end"]
C = {f"S_{k.upper()}": S(k) for k in ORDER}
C.update({f"E_{k.upper()}": E(k) for k in ORDER[:-1]})
C.update(dict(
    GAME=cue("cold", "game"), BEER=cue("cold", "beer"), DREAMS0=cue("cold", "dreams"), SCIENCE=cue("cold", "science"),
    LOOK=cue("stakes", "look"), CLOSED=cue("stakes", "closed"), EARS=cue("stakes", "ears"), OPEN0=cue("stakes", "open"),
    INTO=cue("recap", "into"), OUTA=cue("recap", "out"), WHO=cue("recap", "who"),
    MIT=cue("glove", "MIT"), GLOVE=cue("glove", "glove"), DRIFT=cue("glove", "drift"), VOICE=cue("glove", "voice"), DREAMIT=cue("glove", "dream"),
    DOOR=cue("gate", "doorway"), ROOM=cue("gate", "room"), ALREADY=cue("gate", "already"),
    STORIES=cue("creative", "creative"), LAB=cue("creative", "lab"), TDI=cue("creative", "targeted"),
    NW=cue("app", "Northwestern"), PHONE=cue("app", "phone"), SOUND=cue("app", "sound"), USERS=cue("app", "Users"), FEWER=cue("app", "fewer"), TWO=cue("app", "two"),
    NUDGED=cue("so", "nudged"), SO_GLOVE=cue("so", "glove"), SO_SOUND=cue("so", "sound"), SO_APP=cue("so", "app"),
    BORROWED=cue("ad", "borrowed"), FILM=cue("ad", "film"), EIGHT=cue("ad", "eight-hour"), NIGHT=cue("ad", "night"), PUTAD=cue("ad", "ad"),
    NORES=cue("result", "None"), CLEAR=cue("result", "clear"), BUSINESS=cue("result", "open"),
    FORTY=cue("letter", "forty"), SIGNED=cue("letter", "signed"), WARN=cue("letter", "warning"), PLAY=cue("letter", "playground"),
    STARTUPS=cue("band", "startups"), HEADBAND=cue("band", "headband"), ULTRA=cue("band", "ultrasound"), PRE=cue("band", "Pre-orders"),
    WAVES=cue("how", "brain"), AIMS=cue("how", "aims"), DEEP=cue("how", "deep"),
    PROOF=cue("proof", "proof"), NONE=cue("proof", "none"),
    TOOLS=cue("why", "tools"), W_GLOVE=cue("why", "glove"), W_SOUND=cue("why", "sound"), W_APP=cue("why", "app"), W_BAND=cue("why", "headband"),
    REAL=cue("why", "real"), WHOGETS=cue("why", "who"), EYES=cue("why", "eyes"), TOTAL=TL.total))

# ---- shot list (one camera set-up each; shared with render.py for tags and the T1–T3 check) -----------------------------
_ = C
SHOTS = [("bed_top", 0.0), ("bed_bubble", _["DREAMS0"] - .1), ("eye_open", _["S_STAKES"] - .05), ("eye_ear", _["EARS"] - .15),
         ("bubble_in", _["S_RECAP"] - .05), ("senders", _["WHO"] - .15),
         ("map_mit", _["S_GLOVE"] - .05), ("hand", _["GLOVE"] + .9), ("whisper", _["VOICE"] - .15),
         ("door", _["S_GATE"] - .05), ("pages", _["S_CREATIVE"] - .05), ("pages2", _["LAB"] - .3),
         ("map_nw", _["S_APP"] - .05), ("phone", _["SOUND"] - .2), ("week", _["USERS"] - .15),
         ("orbit3", _["S_SO"] - .05), ("film", _["S_AD"] - .05), ("clock", _["EIGHT"] - .15), ("adin", _["PUTAD"] - .4),
         ("nodata", _["S_RESULT"] - .05), ("open", _["CLEAR"] - .2),
         ("forty", _["S_LETTER"] - .05), ("letter", _["SIGNED"] - .2), ("fence", _["PLAY"] - .3),
         ("band_far", _["S_BAND"] - .05), ("band_on", _["HEADBAND"] - .15), ("band_led", _["ULTRA"] - .2),
         ("head_xray", _["S_HOW"] - .05), ("empty", _["S_PROOF"] - .05),
         ("tools4", _["S_WHY"] - .05), ("dark", _["REAL"] - .15), ("eye_end", _["WHOGETS"] - .2)]
C["SHOTS"] = [[n, round(t, 3)] for n, t in SHOTS]
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "three"), exist_ok=True)
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1)
    for n, t in SHOTS: print(f"{n}={t:.2f}", end="  ")
