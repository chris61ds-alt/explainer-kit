"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from tips import Timeline
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "nuts": .3, "cocoa": .3, "palm": .4, "reveal": .85, "why": .3}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
C = dict(CROSSED=cue("hook", "crossed"), WORLD=cue("hook", "world"), WATCH=cue("hook", "Watch"), FILL=cue("hook", "fill"),
         S_NUT=S("nuts"), TWO=cue("nuts", "two"), TURKEY=cue("nuts", "Turkey"), E_NUT=E("nuts"),
         S_COC=S("cocoa"), HALF=cue("cocoa", "half"), IVORY=cue("cocoa", "Ivory"), E_COC=E("cocoa"),
         S_PALM=S("palm"), FOUR=cue("palm", "four"), INDO=cue("palm", "Indonesia"), E_PALM=E("palm"),
         S_REV=S("reveal"), FROST=cue("reveal", "frost"), FELL=cue("reveal", "fell"), THIRD=cue("reveal", "third"), E_REV=E("reveal"),
         S_WHY=S("why"), ONE1=cue("why", "One"), FROST2=cue("why", "frost"), EVERY=cue("why", "Every"), TOTAL=TL.total)
if __name__ == "__main__":
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1); print(json.dumps({k: round(v, 2) for k, v in C.items()}))
