"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from cute import Timeline
TL = Timeline(HERE, lead=.05, gaps={"cold": .2, "stakes": .55, "recap": .45, "kyoto": .4, "learn": .35, "score": .45, "but": .35,
                                    "paint": .4, "hour": .85, "so": .6, "eeg": .45, "data": .55, "law": .7, "why": .6}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "recap", "kyoto", "learn", "score", "but", "paint", "hour", "so", "eeg", "data", "law", "why", "end"]
C = {f"S_{k.upper()}": S(k) for k in ORDER}
C.update({f"E_{k.upper()}": E(k) for k in ORDER[:-1]})
C.update(dict(
    SCANNER=cue("cold", "scanner"), COMPUTER=cue("cold", "computer"), GUESSED=cue("cold", "guessed"), DREAMING=cue("cold", "dreaming"),
    NOBODY=cue("stakes", "nobody"), PARTNER=cue("stakes", "partner"), BOSS=cue("stakes", "boss"), SOFAR=cue("stakes", "far"),
    SEND=cue("recap", "send"), READS=cue("recap", "reads"),
    KYOTO=cue("kyoto", "Kyoto"), WOKEN=cue("kyoto", "woken"), K200=cue("kyoto", "two"), AGAIN=cue("kyoto", "again"), ASKED=cue("kyoto", "asked"), SEE=cue("kyoto", "see"),
    PHOTOS=cue("learn", "photos"), PATTERNS=cue("learn", "patterns"), CAR=cue("learn", "car"), MAN=cue("learn", "man"), COMP=cue("learn", "computer"),
    SIX=cue("score", "six"), NOTPERF=cue("score", "perfect"), NOTCHANCE=cue("score", "chance"),
    NAME=cue("but", "name"), PAINTW=cue("but", "paint"),
    OSAKA=cue("paint", "Osaka"), IMAGEAI=cue("paint", "image"), REDREW=cue("paint", "redrew"),
    ISRAEL=cue("hour", "Israel"), ONEH=cue("hour", "one"), NEWP=cue("hour", "new"), FORTY=cue("hour", "forty"),
    REBUILT=cue("so", "rebuilt"), NEXT=cue("so", "next"),
    ITALY=cue("eeg", "Italy"), NOTUBE=cue("eeg", "tube"), EEG=cue("eeg", "EEG"), HEADBAND=cue("eeg", "headband"),
    HOLDS=cue("data", "holds"), THIRTY=cue("data", "thirty"), T29=cue("data", "twenty-nine"), ACCESS=cue("data", "access"),
    CHILE=cue("law", "Chile"), COLORADO=cue("law", "Colorado"), CALI=cue("law", "California"),
    TUBE=cue("why", "tube"), BAND=cue("why", "headband"), FALL=cue("why", "fall"), SENDS=cue("why", "sends"), COMPANY=cue("why", "company."), ONEDAY=cue("why", "one"), READ=cue("why", "read"), WAKE=cue("why", "wake"),
    TOTAL=TL.total))
_ = C
SHOTS = [("scan_in", 0.0), ("scan_ring", _["COMPUTER"] - .15), ("bubble_dark", _["S_STAKES"] - .05), ("bubble_crack", _["PARTNER"] - .2),
         ("recap_in", _["S_RECAP"] - .05), ("recap_out", _["READS"] - .5),
         ("map_kyoto", _["S_KYOTO"] - .05), ("wake", _["WOKEN"] + .25), ("ask", _["ASKED"] - .2),
         ("photos", _["S_LEARN"] - .05), ("patterns", _["PATTERNS"] - .2),
         ("tally", _["S_SCORE"] - .05), ("paper", _["NOTPERF"] - .3),
         ("noname", _["S_BUT"] - .05),
         ("map_osaka", _["OSAKA"] - .25), ("diffuse", _["IMAGEAI"] - .2),
         ("map_israel", _["ISRAEL"] - .55), ("hours40", _["ONEH"] - .25),
         ("next", _["S_SO"] - .05),
         ("map_pavia", _["ITALY"] - .2), ("eegband", _["NOTUBE"] - .2),
         ("devices", _["S_DATA"] - .05), ("server", _["T29"] - .3),
         ("globe", _["S_LAW"] - .05), ("globe_us", _["COLORADO"] - .3),
         ("tube_band", _["S_WHY"] - .05), ("band_sleep", _["FALL"] - .3), ("data_out", _["SENDS"] - .2), ("read_first", _["ONEDAY"] - .2)]
C["SHOTS"] = [[n, round(t, 3)] for n, t in SHOTS]
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "three"), exist_ok=True)
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1)
    prev = None
    for n, t in SHOTS:
        if prev: print(f"{prev[0]}={t - prev[1]:.1f}", end="  ")
        prev = (n, t)
    print(prev[0], f"{C['TOTAL'] - prev[1]:.1f}", "TOTAL", round(C["TOTAL"], 2))
