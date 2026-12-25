"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from cute import Timeline
TL = Timeline(HERE, lead=.05, gaps={"cold": .5, "stakes": .6, "question": .7, "drop": .5, "pulse": .6, "light": .6, "vacuum": .6,
                                    "mirror": 1.0, "layers": .5, "mask": .5, "wafer": .6, "size": .7, "why": 1.1}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
ORDER = ["cold", "stakes", "question", "drop", "pulse", "light", "vacuum", "mirror", "layers", "mask", "wafer", "size", "why", "end"]
C = {f"S_{k.upper()}": S(k) for k in ORDER}
C.update({f"E_{k.upper()}": E(k) for k in ORDER[:-1]})
C.update(dict(
    LASER=cue("cold", "laser"), TIN=cue("cold", "drop of tin"), F50=cue("cold", "fifty thousand"), HOTTER=cue("cold", "hotter"), SUN=cue("cold", "the sun"),
    TINYSUN=cue("stakes", "tiny sun"), PHONE=cue("stakes", "your phone"), LAMP=cue("stakes", "any lamp"),
    OPEN=cue("question", "open"), FOLLOW=cue("question", "follow"),
    GEN=cue("drop", "generator"), HAIR=cue("drop", "human hair"), M70=cue("drop", "seventy"),
    WEAK=cue("pulse", "weak"), PANCAKE=cue("pulse", "pancake"), STRONG=cue("pulse", "much stronger"), PLASMA=cue("pulse", "plasma"), DEG=cue("pulse", "two hundred"),
    GLOWS=cue("light", "glows"), NM=cue("light", "thirteen"), HAIR2=cue("light", "human hair"), WIDER=cue("light", "wider"),
    AIR=cue("vacuum", "air and glass"), VAC=cue("vacuum", "vacuum"), NOLENS=cue("vacuum", "no lenses"), MIRRORS=cue("vacuum", "only mirrors"),
    ABSURD=cue("mirror", "absurd"), GERMANY=cue("mirror", "germany"), BUMP=cue("mirror", "biggest bump"), TENTH=cue("mirror", "a tenth"),
    HUNDRED=cue("layers", "a hundred"), TUNED=cue("layers", "tuned"),
    MASKW=cue("mask", "the mask"), BLUEPRINT=cue("mask", "blueprint"), MIRRORTOO=cue("mask", "mirror too"), WAFERW=cue("mask", "silicon wafer"),
    W170=cue("wafer", "more than"), BILLION=cue("wafer", "ten billion"), NAIL=cue("wafer", "fingernail"),
    BUS=cue("size", "bus"), PARTS=cue("size", "hundred thousand"), SHIP=cue("size", "shipping"), CONT=cue("size", "forty containers"), TRUCKS=cue("size", "twenty trucks"), PLANES=cue("size", "three cargo"),
    PRECISE=cue("why", "most precise"), CATCH=cue("why", "catch"), EXPLODE=cue("why", "exploding"), F50B=cue("why", "fifty thousand"), HOLDING=cue("why", "holding"),
    TOTAL=TL.total))
_ = C
SHOTS = [("shot", 0.0), ("sun", _["HOTTER"] - .6),
         ("tinysun", _["S_STAKES"] - .05), ("phone", _["PHONE"] - .5),
         ("open", _["S_QUESTION"] - .05),
         ("gen", _["S_DROP"] - .05), ("hair", _["HAIR"] - .8),
         ("pancake", _["S_PULSE"] - .05), ("plasma", _["STRONG"] - .3),
         ("euv", _["S_LIGHT"] - .05), ("scale", _["NM"] - .3),
         ("air", _["S_VACUUM"] - .05), ("vac", _["VAC"] - .5),
         ("mirror", _["S_MIRROR"] - .05), ("map_de", _["GERMANY"] - .4),
         ("layers", _["S_LAYERS"] - .05),
         ("mask", _["S_MASK"] - .05), ("down", _["MIRRORTOO"] - .5),
         ("wafer", _["S_WAFER"] - .05), ("transistors", _["BILLION"] - .6),
         ("bus", _["S_SIZE"] - .05), ("ship", _["SHIP"] - .4),
         ("why", _["S_WHY"] - .05), ("drop2", _["EXPLODE"] - .6), ("final", _["F50B"] - .4)]
C["SHOTS"] = [[n, round(t, 3)] for n, t in SHOTS]
if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "three"), exist_ok=True)
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1)
    prev = None
    for n, t in SHOTS:
        if prev: print(f"{prev[0]}={t - prev[1]:.1f}", end="  ")
        prev = (n, t)
    print(prev[0], f"{C['TOTAL'] - prev[1]:.1f}", "TOTAL", round(C["TOTAL"], 2))
