"""Trace walls/doors from grayscale line-art maps. Usage: trace.py in.png out.json [--dark T] [--open K] [--invert] [--scale S]"""
import cv2, numpy as np, json, sys, argparse
ap = argparse.ArgumentParser(); ap.add_argument("inp"); ap.add_argument("out")
ap.add_argument("--dark", type=int, default=120); ap.add_argument("--open", type=int, default=7)
ap.add_argument("--cave", action="store_true", help="white caves on black: wall = boundary of black")
ap.add_argument("--eps", type=float, default=2.0); ap.add_argument("--minarea", type=int, default=150)
ap.add_argument("--clear", action="append", default=[], help="x0,y0,x1,y1 region to ignore")
ap.add_argument("--nodoors", action="store_true")
a = ap.parse_args()
im = cv2.imread(a.inp, cv2.IMREAD_UNCHANGED)
if im.ndim == 3:
    if im.shape[2] == 4: im = cv2.cvtColor(im, cv2.COLOR_BGRA2BGR)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
else: g = im
H, W = g.shape
dark = (g < a.dark).astype(np.uint8) * 255
k = np.ones((a.open, a.open), np.uint8)
wall = cv2.morphologyEx(dark, cv2.MORPH_OPEN, k)
for r in a.clear:
    x0, y0, x1, y1 = map(int, r.split(",")); wall[y0:y1, x0:x1] = 0
doors, bars = [], []
if not a.cave and not a.nodoors:
    # white holes enclosed in walls: doors (small) and windows (longer)
    near = cv2.dilate(wall, np.ones((25, 25), np.uint8))
    white = ((g > 240) & (near > 0)).astype(np.uint8) * 255
    n, lab, st, _ = cv2.connectedComponentsWithStats(white)
    for i in range(1, n):
        x, y, w, h, ar = map(int, st[i])
        lo, hi = min(w, h), max(w, h)
        if not (2 <= lo <= 12 and 9 <= hi <= 70 and ar >= 0.5 * w * h): continue
        # must be flanked by wall on both long-axis ends
        if w >= h:
            l = wall[max(0, y - 1):y + h + 1, max(0, x - 14):x].max() if x > 14 else 0; r = wall[max(0, y - 1):y + h + 1, x + w:x + w + 14].max()
        else:
            l = wall[max(0, y - 14):y, max(0, x - 1):x + w + 1].max() if y > 14 else 0; r = wall[y + h:y + h + 14, max(0, x - 1):x + w + 1].max()
        if l < 100 or r < 100: continue
        kind = "door" if hi <= 32 else "bars"
        if w >= h:
            cy = y + h / 2
            # clear wall across its thickness
            t0, t1 = y, y + h
            while t0 > 0 and wall[t0 - 1, x + w // 2]: t0 -= 1
            while t1 < H and wall[t1, x + w // 2]: t1 += 1
            wall[max(0, t0 - 1):t1 + 1, x:x + w] = 0
            seg = [x - 7, round(cy), x + w + 7, round(cy)]
            walls_extra = [[x, t0, x, t1], [x + w, t0, x + w, t1]]
        else:
            cx = x + w / 2
            t0, t1 = x, x + w
            while t0 > 0 and wall[y + h // 2, t0 - 1]: t0 -= 1
            while t1 < W and wall[y + h // 2, t1]: t1 += 1
            wall[y:y + h, max(0, t0 - 1):t1 + 1] = 0
            seg = [round(cx), y - 7, round(cx), y + h + 7]
        (doors if kind == "door" else bars).append(seg)
if not a.cave:
    dk = (g < 140)
    for horiz in (True, False):
        kk = np.ones((1, 61), np.uint8) if horiz else np.ones((61, 1), np.uint8)
        cl = cv2.morphologyEx(wall, cv2.MORPH_CLOSE, kk)
        gap = ((cl > 0) & (wall == 0)).astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(gap)
        for i in range(1, n):
            x, y, w, h, ar = map(int, st[i])
            if horiz and not (5 <= h <= 26 and w >= 6): continue
            if not horiz and not (5 <= w <= 26 and h >= 6): continue
            if any(min(d[0], d[2]) - 3 <= x + w / 2 <= max(d[0], d[2]) + 3 and min(d[1], d[3]) - 3 <= y + h / 2 <= max(d[1], d[3]) + 3 for d in doors): continue
            if horiz: e1, e2 = dk[y:y + 3, x:x + w].any(0).mean(), dk[y + h - 3:y + h, x:x + w].any(0).mean()
            else: e1, e2 = dk[y:y + h, x:x + 3].any(1).mean(), dk[y:y + h, x + w - 3:x + w].any(1).mean()
            if e1 > 0.7 and e2 > 0.7:
                seg = [x - 2, y + h // 2, x + w + 2, y + h // 2] if horiz else [x + w // 2, y - 2, x + w // 2, y + h + 2]
                (doors if (w if horiz else h) <= 30 else bars).append(seg)
n, lab, st, _ = cv2.connectedComponentsWithStats(wall)
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if (w < 48 and h < 48 and ar < 1400) or ar < 60: wall[lab == i] = 0
def anchored(d):
    ok = 0
    for (x, y) in ((d[0], d[1]), (d[2], d[3])):
        ok += wall[max(0, y - 10):y + 11, max(0, x - 10):x + 11].any()
    return ok == 2
doors = [d for d in doors if anchored(d)]; bars = [b for b in bars if anchored(b)]
mode = cv2.RETR_LIST
cnts, _ = cv2.findContours(wall, mode, cv2.CHAIN_APPROX_NONE)
segs = []
for c in cnts:
    if cv2.contourArea(c) < a.minarea and len(c) < 60: continue
    p = cv2.approxPolyDP(c, a.eps, True)[:, 0, :]
    for i in range(len(p)):
        x0, y0 = p[i]; x1, y1 = p[(i + 1) % len(p)]
        if (x0, y0) != (x1, y1): segs.append([int(x0), int(y0), int(x1), int(y1)])
json.dump({"w": W, "h": H, "walls": segs, "doors": [{"c": d, "kind": "door"} for d in doors] + [{"c": b, "kind": "bars"} for b in bars]}, open(a.out, "w"))
# preview
pv = cv2.cvtColor(g, cv2.COLOR_GRAY2BGR) if g.ndim == 2 else im.copy()
for s in segs: cv2.line(pv, tuple(s[:2]), tuple(s[2:]), (0, 0, 255), 2)
for d in doors: cv2.line(pv, tuple(d[:2]), tuple(d[2:]), (255, 0, 0), 3)
for b in bars: cv2.line(pv, tuple(b[:2]), tuple(b[2:]), (0, 200, 0), 3)
cv2.imwrite(a.out.replace(".json", ".jpg"), pv)
print(a.inp, "walls", len(segs), "doors", len(doors), "windows", len(bars))
