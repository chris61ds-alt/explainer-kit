"""Render the three.js scene frame by frame (headless Chromium, SwiftShader).
   python3 shoot.py all          -> frames/0000.png … at 30 fps over the whole episode
   python3 shoot.py 0.5 3 7.2    -> test frames test_<t>.png"""
import asyncio, sys, os, json, time, http.server, threading, functools
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=HERE)); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
async def main(args):
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 710})
        pg.on('console', lambda m: None if 'GL Driver' in m.text else print('console:', m.text))
        pg.on('pageerror', lambda e: print('PAGEERROR', e))
        await pg.goto(f'http://127.0.0.1:{port}/index.html'); await pg.wait_for_function('window.isReady === true', timeout=60000)
        if args and args[0] in ('all', 'range'):
            total = json.load(open(os.path.join(HERE, 'cues.json')))['TOTAL']; os.makedirs(os.path.join(HERE, 'frames'), exist_ok=True)
            n = int(total * FPS) + 2; t0 = time.time()
            lo, hi = (int(float(args[1]) * FPS), int(float(args[2]) * FPS) + 1) if args[0] == 'range' else (0, n)
            for i in range(lo, min(hi, n)):
                await pg.evaluate(f'renderAt({i / FPS})'); await pg.screenshot(path=os.path.join(HERE, 'frames', f'{i:04d}.png'))
                if i % 100 == 0: print(i, '/', n, round(time.time() - t0), 's', flush=True)
        else:
            for t in map(float, args):
                await pg.evaluate(f'renderAt({t})'); await pg.screenshot(path=os.path.join(HERE, f'test_{t}.png'))
        await b.close()
asyncio.run(main(sys.argv[1:]))
