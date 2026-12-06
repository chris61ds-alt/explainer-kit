"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from tips import Timeline
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "copper": .3, "lithium": .3, "cobalt": .45, "reveal": .85, "why": .3}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
C = dict(DUG=cue("hook", "dug"), ALL=cue("hook", "all"), WORLD=cue("hook", "world"), WATCH=cue("hook", "Watch"), SAIL=cue("hook", "sail"),
         S_COP=S("copper"), CHILE=cue("copper", "Chile"), THIRDS=cue("copper", "two"), PACIFIC=cue("copper", "Pacific"), E_COP=E("copper"),
         S_LI=S("lithium"), AUS=cue("lithium", "Australia"), NINETY=cue("lithium", "Ninety"), E_LI=E("lithium"),
         S_CO=S("cobalt"), CONGO=cue("cobalt", "Congo"), TRUCKED=cue("cobalt", "Trucked"), SHIPPED=cue("cobalt", "shipped"), E_CO=E("cobalt"),
         S_REV=S("reveal"), YET=cue("reveal", "Yet"), NINETEEN=cue("reveal", "nineteen"), E_REV=E("reveal"),
         S_WHY=S("why"), DIGS=cue("why", "digs"), COOKS=cue("why", "cooks"), TOTAL=TL.total)
if __name__ == "__main__":
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1); print(json.dumps({k: round(v, 2) for k, v in C.items()}))
