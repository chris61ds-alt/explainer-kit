"""frames.py epNNN_x out.png t1 t2 ... – render single frames (no audio/video) to check the opening. 30.11.2026"""
import sys, os, importlib.util
from PIL import Image, ImageDraw
ep = sys.argv[1]; out = os.path.abspath(sys.argv[2]); ts = [float(x) for x in sys.argv[3:]]
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/"; os.chdir(K + ep); sys.path.insert(0, K + "shared")
sys.argv = [sys.argv[0], "x.png"]
spec = importlib.util.spec_from_file_location("m", "render.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
import cute
ims = []
for t in ts:
    img = Image.new("RGB", (1080, 1920), (250, 250, 248)); d = ImageDraw.Draw(img)
    r = m.EP.draw(img, d, t); img = r if isinstance(r, Image.Image) else img
    ImageDraw.Draw(img).text((20, 20), f"{t:.1f}s", fill=(255, 0, 0)); ims.append(img.resize((270, 480)))
c = Image.new("RGB", (270 * len(ims), 480)); [c.paste(i, (270 * k, 0)) for k, i in enumerate(ims)]; c.save(out); print(out)
