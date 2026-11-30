"""cover_only.py epNNN_x out.png – render only the cover, without voice files (Timeline stubbed). 30.11.2026"""
import sys, os, importlib.util
ep = os.path.abspath(sys.argv[1]); out = os.path.abspath(sys.argv[2])
sys.path.insert(0, os.path.join(ep, "..", "shared")); os.chdir(ep)
import cute
class _T(dict):
    def __missing__(self, k): return {"start": 1.0, "dur": 1.0, "text": "", "words": []}
class StubTL:
    def __init__(self, *a, **k): self.T = _T(); self.total = 60.0
    def S(self, k): return 1.0
    def E(self, k): return 2.0
    def cue(self, *a, **k): return 1.5
    def current(self, t): return None
    def __getattr__(self, n): return lambda *a, **k: 1.0
cute.Timeline = StubTL
sys.argv = [sys.argv[0], "x.png"]
spec = importlib.util.spec_from_file_location("m", "render.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
print(m.EP.make_cover(out))
