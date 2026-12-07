"""Automatic rule check (25.11.2026, after Chris noticed rules being forgotten). Checks the ⚙ rules of REGELN.md on the
finished episode. Used by build.py; standalone: python3 shared/rulecheck.py epXX_name"""
import json, os, re, sys, json, subprocess
import numpy as np

LEN = {"standard": (24, 32), "stand": (24, 32), "cliche": (24, 32), "map": (24, 32), "riddle": (24, 34), "pour": (24, 34), "race": (24, 40), "story": (40, 75), "doku": (28, 75), "dokulong": (90, 135), "mystery": (28, 75), "board": (45, 120), "top3": (45, 120), "data": (30, 60)}   # data: remakes of the data reels in the new narration (27.11.2026)                     # doku: Chris 26.11.2026 "zügiger"
DARK_OK = {"race", "doku", "dokulong", "mystery", "board", "top3", "data"}   # data: remakes keep their original look             # race: provisional (25.11.2026) · doku: dark archive look, Chris OK 26.11.2026
BAND = (470, 1180)


def motion(mp4, total):
    """per-frame mean abs difference inside the object band (10 fps, 270 px wide, grey)"""
    h = (BAND[1] - BAND[0]) // 4
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"fps=10,crop=1080:{BAND[1] - BAND[0]}:0:{BAND[0]},scale=270:{h},format=gray",
                          "-f", "rawvideo", "-"], capture_output=True).stdout
    F = np.frombuffer(raw, np.uint8).reshape(-1, h, 270).astype(np.float32)
    return np.abs(np.diff(F, axis=0)).mean(axis=(1, 2))


def check(ep, mp4, TL):
    s = json.load(open(os.path.join(ep, "script.json"))); src = open(os.path.join(ep, "render.py")).read()
    cap = open(os.path.join(ep, "caption.md")).read() if os.path.exists(os.path.join(ep, "caption.md")) else ""
    kind = s.get("kind"); beats = {b["id"]: b for b in s["beats"]}; out = []
    def r(n, ok, msg): out.append((n, bool(ok), msg))
    r("E kind", kind in LEN, f"kind = {kind!r} (standard/stand/cliche/riddle/pour/race/map/story/doku/dokulong/mystery/board/top3/data)")
    r("1 sources", len(s.get("sources", [])) > 0, "sources in script.json")
    hook = beats.get("hook", {}).get("text", "")
    r("4 hook says you", kind in ("story", "doku", "dokulong", "mystery", "board", "top3") or re.search(r"\byour?\b", hook, re.I), f"hook: {hook[:60]}")
    for k, b in beats.items():
        if b.get("key"):
            ks = list(TL.T); i = ks.index(k)
            if i + 1 < len(ks):
                gap = TL.T[ks[i + 1]]["start"] - (TL.T[k]["start"] + TL.T[k]["dur"])
                r("7 pause after key", gap >= .75, f"{k}: {gap:.2f} s (≥ 0.8)")
    r("7 key beat marked", any(b.get("key") for b in s["beats"]), 'one beat with "key": true')
    r("9 end beat", beats.get("end", {}).get("text", "").strip() == "Not just you.", "last beat 'end' = Not just you.")
    lo, hi = LEN.get(kind, (24, 32))
    r("10 length", lo <= TL.total <= hi, f"{TL.total:.1f} s (allowed {lo}–{hi} s for {kind})")
    m = motion(mp4, TL.total)
    r("11 motion from frame 0", m[:5].max() > 1.0, f"max change in the first 0.5 s: {m[:5].max():.2f}")
    still, best, at, end = 0, 0, 0, int((TL.total - 1.0) * 10)
    for i, v in enumerate(m[:end]):
        still = still + 1 if v < .35 else 0
        if still > best: best, at = still, (i - still + 1) / 10
    r("13 nothing stands still", best / 10 <= 1.5, f"longest still stretch {best / 10:.1f} s at {at:.1f} s (≤ 1.5 s)")
    r("14 camera at the payoff", "camera(" in src or "payoff_cam(" in src or "EP.payoff =" in src or "B.cam" in src, "fx2.camera / stand.payoff_cam / doku EP.payoff in render.py")
    # Chris 04.12.2026 (style mix): the terminal/glitch and 3D night styles are dark by design; mark with STYLE = "terminal" / "night3d"
    dark_style = re.search(r'^STYLE\s*=\s*"(terminal|night3d)"', src, re.M) is not None
    r("16 look", kind in DARK_OK or dark_style or ("light_look(" in src and ("shadowed(" in src or "ep=EP" in src)), "light look + shadows (dark only for race, provisional, doku and the terminal / night-3D styles)")
    r("18 caption", cap and "#" not in cap and "👇" in cap and "Source:" in cap, "no hashtags · question + 👇 · Source:")
    if s.get("voice", "").startswith("pocket:"):                                 # 26.11.2026: licence CC BY 4.0 needs a credit
        name = s["voice"][7:]
        r("18 voice credit", f"Voice: Kyutai Pocket TTS ({name}), CC BY 4.0" in cap, f"caption ends with 'Voice: Kyutai Pocket TTS ({name}), CC BY 4.0'")
    if kind in ("mystery", "board"):                                             # mystery format (Chris 26.11.2026)
        # Chris 29.11.2026: "Some said: aliens." is too thin. The myth is told as a REACTION: who believed it, how strongly, what it
        # set off (parents sure of a curse, a bestseller, newspapers, crowds). Still a claim, never stated as fact.
        allt = " ".join(b["text"] for b in s["beats"])
        thin = re.search(r"\b(Some|Others|Manche|Andere) (say|said|think|thought|sagen|sagten|glaubten|meinten)\s*:\s*[\w' -]{1,30}[.!]", allt)
        told = re.search(r"\b(believed|were sure|was sure|convinced|claimed|claims|bestseller|newspapers|papers|headlines|crowds|rumou?rs?|guessed|swore|feared|glaubten|überzeugt|behaupteten|Zeitungen|Bestseller)\b", allt, re.I)
        r("M myth told", told and not thin, "the myth as a reaction (who believed it, how strongly, what it set off) – not 'Some said: X.'" + (f" · thin: {thin.group(0)!r}" if thin else ""))
        r("M loop closed", s["beats"][-2]["id"] == "why", "the why beat closes the loop opened in cold")
    if kind in ("doku", "dokulong", "mystery", "board", "top3"):                             # Vox standards 4 + 5 (28.11.2026)
        keys = [b for b in s["beats"] if b.get("key")]
        r("V4 no answer early", not keys or len(keys) < 2 or TL.T[keys[-1]["id"]]["start"] >= 10.0, "the payoff line (last key beat) never starts in the first 10 s")
        r("V5 real document", "paper_card(" in src or "BoardInsert(" in src or "NewsInsert(" in src, "at least one real document: newspaper clipping, book/study title card or quote card")
    if kind == "board":                                                          # Chris 26.11.2026: "nicht nur Karten"
        r("B cut-aways", "EP.inserts" in src and src.count("Insert(") >= 3, "board mixes in film / pictures / drawings / newspapers (EP.inserts, ≥ 3 kinds or clips)")
    if kind in ("doku", "dokulong", "mystery", "board", "top3"):                             # doku look (26.11.2026)
        r("D credits", "credit=" in src or os.path.exists(os.path.join(ep, "img", "credits.json")), "every picture has a credit line (title · artist · licence)")
    if kind in ("story", "doku", "dokulong", "mystery", "board"):                            # rules 19-23 (25.11.2026)
        ids = [b["id"] for b in s["beats"]]
        r("19 cold open first", ids[:1] == ["cold"], "first beat id 'cold' (the climax, not a question)")
        r("20 stakes in 10 s", "stakes" in TL.T and TL.T["stakes"]["start"] < 10, "beat 'stakes' starts within 10 s")
        txt = " ".join(b["text"] for b in s["beats"])
        r("22 but / so", re.search(r"\b(But|Doch|Aber)\b", txt) and re.search(r"\b(So|also|Also|Deshalb|Darum)\b", txt), "at least one 'But' and one 'So' (German: Doch/Aber + also/Deshalb)")
        pl = s.get("plant", ""); early = " ".join(b["text"] for b in s["beats"][:2]).lower()
        r("23 plant & payoff", pl and pl.lower() in early and pl.lower() in beats.get("why", {}).get("text", "").lower(), f"plant {pl!r} in the first two beats and in 'why'")
    # ---- expert review 28.11.2026 (story · visual · growth · fact-check, two rounds; Chris OK) -------------------------
    # strict (FAIL) from No. 183 on; older episodes get the same checks as warnings so remakes can be brought up to date
    no = int(re.match(r"ep(\d+)", os.path.basename(ep.rstrip("/"))).group(1)) if re.match(r"ep(\d+)", os.path.basename(ep.rstrip("/"))) else 0
    strict = no >= 183
    def x(n, ok, msg): out.append((n, bool(ok) or not strict, msg if ok or strict else "WARN · " + msg))
    spoken = [b for b in s["beats"] if b["id"] != "end"]; said = " ".join(b["text"] for b in spoken)
    NUMW = r"\b(\d|hundred|thousand|million|billion|percent|per cent|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|eleven|twelve|thirteen|fifteen|eighteen|nineteen|half|third|quarter)"
    claimed = {c.get("beat") for c in s.get("claims", []) if c.get("src") and c.get("url")}
    loose = [b["id"] for b in spoken if re.search(NUMW, b["text"], re.I) and b["id"] not in claimed]
    x("X1 claims ledger", not loose, "every beat with a number has a claim in script.json 'claims' (beat, say, src, url, accessed)" + (f" · missing: {', '.join(loose)}" if loose else ""))
    if re.search(r"\b(claims?|not every expert|disputed|contested|not peer|self-reported|developing)\b", cap, re.I):
        x("X2 spoken hedge", re.search(r"\b(claims?|may|might|maybe|probably|likely|not every|for now|if it holds|most experts|reportedly|suggests?|at least|say|says|admit|admits|vielleicht|wahrscheinlich|behauptet)\b", said, re.I),
          "the caption has a caveat, so the voice says one too (max ~6 words)")
    STOP = set("the a an and or but so of to in on at for with from by is are was were be it its this that they them their there what who how why not no just one".split())
    cw = lambda t: {w for w in re.findall(r"[a-zäöüß']+", t.lower()) if len(w) > 3 and w not in STOP}
    why, cold = cw(beats.get("why", {}).get("text", "")), cw(beats.get("cold", beats.get("hook", {})).get("text", "")) | cw(beats.get("today", {}).get("text", ""))
    why -= {w for w in cw(s.get("plant", ""))}
    ov = len(why & cold) / max(1, len(why))
    x("X3 why adds a turn", ov <= .4, f"why repeats {ov:.0%} of cold/today (≤ 40 %): end on a new insight or irony, not a summary")
    tt = re.findall(r'title_card\(img, t, [^,]+, [^,]+, "([^"]+)"', src)
    pay = cw(" ".join(beats.get(k, {}).get("text", "") for k in ("so", "turn") if k in beats)) - cw(beats.get("cold", beats.get("hook", {})).get("text", ""))
    hit = [w for w in cw(" ".join(tt)) if w in pay]
    x("X3 no payoff on the title", not hit, "frame-0 title asks, it never answers" + (f" · title gives away: {', '.join(hit)}" if hit else ""))
    nb = len(spoken); cap_b = max(6, int(np.ceil(9 * TL.total / 60)))
    x("X4 beats", nb <= cap_b, f"{nb} spoken beats for {TL.total:.0f} s (≤ {cap_b}: ≤ 9 per 60 s)")
    x("X5 caption question", re.search(r"\bA\)[^\n]*\bB\)", cap), "caption ends with a real choice: 'A) … B) … C) … 👇' plus a bonus fact instead of a copy of the script")
    if kind in ("doku", "dokulong", "mystery", "board", "top3"):
        x("X6 doku says you", re.search(r"\b(you|your|du|dich|dein|ihr)\b", beats.get("stakes", {}).get("text", ""), re.I), "the stakes beat speaks to the viewer ('you')")
    if re.search(r"\b(Claude|Anthropic)\b", said):
        x("X7 COI disclosure", "Disclosure" in cap and "SCRIPT WRITTEN WITH CLAUDE" in src and "CLAIM" in src,
          "story about Claude/Anthropic: disclosure in caption + on screen (credit line), CLAIM stamp, one independent source")
    # X9 (Chris 29.11.2026): never open on a date. (04.12.: a spoken year needs two number words: "eighteen ninety"; "eighteen foods" is a count)
    # X9 (Chris 29.11.2026): never open on a date. The first spoken sentence is the strangest fact; the date lives in the kicker.
    first = re.split(r"(?<=[.!?:])\s", (s["beats"][0]["text"] if s["beats"] else "").strip())[0]
    DATE = r"(january|february|march|april|may|june|july|august|september|october|november|december|monday|tuesday|wednesday|thursday|friday|saturday|sunday|(?:sixteen|seventeen|eighteen|nineteen|twenty) (?:hundred|oh|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)|two thousand|\d{3,4}|januar|februar|märz|mai|juni|juli|oktober|dezember|achtzehn|neunzehn|siebzehn|zweitausend)"
    bad = re.match(r"^(the year is |it's |it is |in |im jahr |es ist )?" + DATE + r"\b", first, re.I) or re.match(r"^[A-ZÄÖÜ][\w'-]+( [A-Z][\w'-]+)?, " + DATE + r"\b", first, re.I)
    out.append(("X9 no date first", not bad, f"the first sentence starts with a date: {first[:40]!r} (date → kicker on screen)" if bad else "first sentence is the hook, not a date"))
    # X10 (Chris 29.11.2026: "der Check müsste prüfen, ob der Anfang spannend ist"). A script can't measure suspense, so two
    # parts: (a) mechanical red flags on the first ~3 s (≈ 9 spoken words), (b) hook_review.json: a fresh reviewer scores the
    # opening 1–5 on curiosity gap · concrete image · stakes · surprise · clarity; ≥ 4 needed (strict from No. 184).
    w9 = " ".join(re.findall(r"[\w'’-]+[?!.]?", (s["beats"][0]["text"] if s["beats"] else ""))[:9])
    SETUP = r"^(the year is|once upon|imagine|let's|let me|in this (video|reel)|today we|have you ever wondered|did you know|this is the story|meet )"
    HOOK = r"(\d|\?|\byou(r)?\b|\b(never|nobody|no one|nothing|yet|empty|dead|died|bodies|blood|gone|vanish\w*|lost|secret|wrong|impossible|million|billion|hundreds|thousands|millions|terrified|alone|forbidden|pus|stays? asleep|toothache|but|only|every|zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|eighteen|twenty|thirty|forty|fifty|hundred|thousand)\b)"
    flags = []
    if re.search(SETUP, w9, re.I): flags.append("starts with a set-up phrase")
    if not re.search(HOOK, w9, re.I) and not re.match(r"this\b", w9, re.I): flags.append("no number, 'you', question or tension word in the first ~3 s")
    if len(first.split()) > 18: flags.append(f"first sentence has {len(first.split())} words (≤ 18)")
    out.append(("X10a hook red flags", not flags, "; ".join(flags) + f" · {w9!r}" if flags else f"first 3 s: {w9!r}"))
    hr = os.path.join(ep, "hook_review.json")
    rv = json.load(open(hr)) if os.path.exists(hr) else {}
    # Chris 04.12.2026: he can approve an opening himself when the reviewer stays below 4 ("chris_ok": true, real score kept)
    okr = (rv.get("score", 0) >= 4 or rv.get("chris_ok") is True) and rv.get("hook", "") == (s["beats"][0]["text"] if s["beats"] else "")
    out.append(("X10b hook review", okr or no < 184, (f"reviewer {rv.get('score')}/5: {rv.get('why', '')[:80]}" if rv else "hook_review.json missing (fresh reviewer scores the opening ≥ 4/5)")
                + ("" if okr or not rv else " · score < 4 or hook text changed since review")))
    # V6/V7 (Chris 29.11.2026: "mehr Abwechslung, gerne Zeichnungen, Jahre und Mengen visuell zeigen, mehr Details")
    if kind in ("doku", "dokulong", "mystery", "board", "top3"):
        media = {"photo": "Shot(" in src, "map": "MapInsert(" in src, "film": "VideoInsert(" in src,
                 "document": "paper_card(" in src or "BoardInsert(" in src or "NewsInsert(" in src, "drawing": "@sketch" in src or "@lines" in src or "drawing" in src.lower(),
                 "graphic": any(k in src for k in ("year_strip(", "glass_grid(", "Meter(", "compare(", "number_line", "MapInsert(cam"))}
        have = [k for k, v in media.items() if v]
        x("V6 variety", len(have) >= 5 and media["drawing"], f"{len(have)}/6 kinds ({', '.join(have)}); needs ≥ 5 incl. a drawing (Shot img 'name@sketch')")
        viz = sum(src.count(k) for k in ("year_strip(", "glass_grid(", "Meter(", "compare("))
        x("V7 numbers shown", viz >= 3 and ("year_strip(" in src or "glass_grid(" in src),
          f"{viz} number visuals; years / spans / amounts as pictures (year_strip, glass_grid …), not only spoken")
    # T (expert debate 30.11.2026): pace. Per source (one picture file, insert = own source): ≤ 6 s in a row, ≤ 2 uses,
    # ≤ 25 % of runtime. Board format exempt (the wall is the continuous object), data reels have no sources.
    import gc
    EPo = next((o for o in gc.get_objects() if type(o).__name__ in ("DokuEpisode",) and getattr(o, "TL", None) is TL), None)
    if EPo is not None and kind in ("doku", "dokulong", "mystery"):
        segs = []; ts = EPo.shot_times(); end_t = TL.total
        for i, sh in enumerate(EPo.shots):
            segs.append([ts[i], ts[i + 1] if i + 1 < len(ts) else end_t, sh.img])   # a drawing ("x@sketch") is its own visual
        for j, ins in enumerate(getattr(EPo, "inserts", ())):
            a0, a1 = ins[0], ins[1]; new = []
            for t0_, t1_, src_ in segs:
                if t1_ <= a0 or t0_ >= a1: new.append([t0_, t1_, src_]); continue
                if t0_ < a0: new.append([t0_, a0, src_])
                if t1_ > a1: new.append([a1, t1_, src_])
            new.append([a0, a1, f"insert{j}"]); segs = sorted(new)
        merged = []
        for sg in segs:
            if merged and merged[-1][2] == sg[2] and abs(merged[-1][1] - sg[0]) < .05: merged[-1][1] = sg[1]
            else: merged.append(list(sg))
        merged = [m for m in merged if m[1] - m[0] > .05 and m[0] < end_t - 1.5]     # end card excluded
        longest = max(merged[:-1] or merged, key=lambda m: m[1] - m[0])        # the payoff frame is held through `end` (debate: Pin ring on the answer)
        x("T1 ≤ 6 s per picture", longest[1] - longest[0] <= 6.0, f"longest: {longest[2]} {longest[1]-longest[0]:.1f} s at {longest[0]:.1f} s (≤ 6 s; cut to a detail crop or a new source)")
        from collections import Counter
        uses = Counter(m[2] for m in merged); tot = Counter()
        for m in merged: tot[m[2]] += m[1] - m[0]
        many = [f"{k} ×{v}" for k, v in uses.items() if v > 2]
        x("T2 ≤ 2 uses per picture", not many, ", ".join(many) if many else "every picture used ≤ 2×")
        hog = [f"{k} {v / end_t:.0%}" for k, v in tot.items() if v > .25 * end_t]
        x("T3 ≤ 25 % per picture", not hog, ", ".join(hog) if hog else "no picture over 25 % of runtime")
    x("X8 licence", "NO KNOWN RESTRICTIONS" not in src.upper(), "only PD / CC0 / CC BY (not 'no known restrictions')")
    return out


if __name__ == "__main__":
    import importlib.util
    ep = os.path.abspath(sys.argv[1]); name = os.path.basename(ep); sys.path.insert(0, os.path.join(ep, "..", "shared")); os.chdir(ep)
    spec = importlib.util.spec_from_file_location("m", "render.py"); sys.argv = [sys.argv[0], "x.png"]
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    res = check(ep, f"{name}.mp4", mod.TL)
    for n, ok, msg in res: print(("  ok  " if ok else "  FAIL"), n, "·", msg)
    print("rules", "PASS" if all(ok for _, ok, _ in res) else "FAIL")
