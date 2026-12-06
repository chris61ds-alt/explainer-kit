"""timeline + cue times shared by render.py and the three.js scene (three/cues.json)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "shared"))
from tips import Timeline
TL = Timeline(HERE, lead=.05, gaps={"hook": .3, "chip": .35, "machine": .35, "cobalt": .6, "why": .85}, pace="loose")
S, E, cue = TL.S, TL.E, TL.cue
C = dict(FLEW=cue("hook", "flew"), LAST=cue("hook", "last"), S_CHIP=S("chip"), TAIWAN=cue("chip", "Taiwan"), E_CHIP=E("chip"),
         S_MACH=S("machine"), DUTCH=cue("machine", "Dutch"), JETS=cue("machine", "three"), E_MACH=E("machine"),
         S_COB=S("cobalt"), CONGO=cue("cobalt", "Congo"), TRUCK=cue("cobalt", "trucked"), SHIP=cue("cobalt", "shipped"), E_COB=E("cobalt"),
         S_WHY=S("why"), ISLAND=cue("why", "island"), COMPANY=cue("why", "company"), COUNTRY=cue("why", "country"),
         CUT=cue("why", "Cut"), STALL=cue("why", "stall"), TOTAL=TL.total)
if __name__ == "__main__":
    json.dump(C, open(os.path.join(HERE, "three", "cues.json"), "w"), indent=1); print(json.dumps(C, indent=0))
