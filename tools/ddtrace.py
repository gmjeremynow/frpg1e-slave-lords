"""Trace walls and doors from DungeonDraft-style color maps (dark textured void, gray outlined wall bands,
thin brown door strips). Usage: ddtrace.py in.webp out.json [--scale S] [--void LO,HI] [--nodoors] [--noband]
Output (in output pixel space after scale): {"walls": [[x0,y0,x1,y1],...], "doors": [...], "size": [W,H]}"""
import cv2, numpy as np, json, argparse
ap = argparse.ArgumentParser(); ap.add_argument("inp"); ap.add_argument("out")
ap.add_argument("--scale", type=float, default=1.0)
ap.add_argument("--void", default="20,58"); ap.add_argument("--band", default="80,124")
ap.add_argument("--neutral", type=int, default=12)
ap.add_argument("--nodoors", action="store_true"); ap.add_argument("--noband", action="store_true")
ap.add_argument("--novoid", action="store_true")
ap.add_argument("--minvoid", type=int, default=6000)
ap.add_argument("--linelen", type=int, default=45)
ap.add_argument("--eps", type=float, default=3.0)
ap.add_argument("--debug")
ap.add_argument("--clear", action="append", default=[])
ap.add_argument("--pairs", type=int, default=0, help="detect walls as pairs of black lines up to N px apart")
ap.add_argument("--black", type=int, default=28)
ap.add_argument("--add", action="append", default=[], help="x0,y0,x1,y1 force solid")
ap.add_argument("--doorcol", default="32,15,95,175,70,125", help="min r-b, min r-g, r lo, r hi, g lo, g hi")
ap.add_argument("--doorlen", default="30,160")
ap.add_argument("--keep", action="append", default=[])
a = ap.parse_args()
im = cv2.imread(a.inp)
H, W = im.shape[:2]
b, g, r = [im[..., i].astype(np.int16) for i in range(3)]
mx = np.maximum(np.maximum(r, g), b); mn = np.minimum(np.minimum(r, g), b)
v = (r + g + b) // 3
neu = (mx - mn) <= a.neutral
vlo, vhi = map(int, a.void.split(","))
solid = np.zeros((H, W), np.uint8)
if not a.novoid:
    void = (neu & (v >= vlo) & (v <= vhi)).astype(np.uint8) * 255
    void = cv2.medianBlur(void, 9)
    void = cv2.morphologyEx(void, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(void)
    for i in range(1, n):
        if st[i, 4] >= a.minvoid: solid[lab == i] = 255
blk = (v < 22).astype(np.uint8) * 255
if not a.noband:
    blo, bhi = map(int, a.band.split(","))
    band = ((neu & (v >= blo) & (v <= bhi)) | (v < 22)).astype(np.uint8) * 255
    band = cv2.morphologyEx(band, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    L = a.linelen
    bh = cv2.morphologyEx(band, cv2.MORPH_OPEN, np.ones((9, L), np.uint8))
    bv = cv2.morphologyEx(band, cv2.MORPH_OPEN, np.ones((L, 9), np.uint8))
    bb = cv2.bitwise_or(bh, bv)
    # must have black outline nearby on both sides: keep components touching black lines a lot
    solid = cv2.bitwise_or(solid, bb)
if a.pairs:
    bk = (v < a.black).astype(np.uint8) * 255
    L = a.linelen; P = a.pairs
    hz = cv2.morphologyEx(bk, cv2.MORPH_CLOSE, np.ones((P, 1), np.uint8))
    hz = cv2.morphologyEx(hz, cv2.MORPH_OPEN, np.ones((max(5, P // 2), L), np.uint8))
    vt = cv2.morphologyEx(bk, cv2.MORPH_CLOSE, np.ones((1, P), np.uint8))
    vt = cv2.morphologyEx(vt, cv2.MORPH_OPEN, np.ones((L, max(5, P // 2)), np.uint8))
    solid = cv2.bitwise_or(solid, cv2.bitwise_or(hz, vt))
for rr in a.add:
    x0, y0, x1, y1 = map(int, rr.split(",")); solid[y0:y1, x0:x1] = 255
if a.keep:
    km = np.zeros_like(solid)
    for rr in a.keep:
        x0, y0, x1, y1 = map(int, rr.split(",")); km[y0:y1, x0:x1] = 255
    solid[km == 0] = 0
for rr in a.clear:
    x0, y0, x1, y1 = map(int, rr.split(",")); solid[y0:y1, x0:x1] = 0
solid = cv2.morphologyEx(solid, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
# doors: thin brown strips bounded by solid at both ends
doors = []
if not a.nodoors:
    rb, rg, rlo, rhi, glo, ghi = map(int, a.doorcol.split(","))
    dlo, dhi = map(int, a.doorlen.split(","))
    brown = ((r - b >= rb) & (r - g >= rg) & (r >= rlo) & (r <= rhi) & (g >= glo) & (g <= ghi)).astype(np.uint8) * 255
    brown = cv2.morphologyEx(brown, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(brown)
    def hit(y0, y1, x0, x1):
        y0, x0 = max(0, y0), max(0, x0); y1, x1 = min(H, y1), min(W, x1)
        if y1 <= y0 or x1 <= x0: return 0
        return (solid[y0:y1, x0:x1] > 0).mean()
    for i in range(1, n):
        x, y, w, h, ar = map(int, st[i])
        lo, hi = min(w, h), max(w, h)
        if not (2 <= lo <= 14 and dlo <= hi <= dhi and ar >= 0.5 * w * h): continue
        if w >= h:
            cy = y + h // 2
            if hit(cy - 3, cy + 4, x - 44, x - 6) < 0.3 or hit(cy - 3, cy + 4, x + w + 6, x + w + 44) < 0.3: continue
            doors.append([x - 22, cy, x + w + 22, cy])
            solid[max(0, y - 14):y + h + 14, max(0, x - 20):x + w + 20] = 0
        else:
            cx = x + w // 2
            if hit(y - 44, y - 6, cx - 3, cx + 4) < 0.3 or hit(y + h + 6, y + h + 44, cx - 3, cx + 4) < 0.3: continue
            doors.append([cx, y - 22, cx, y + h + 22])
            solid[max(0, y - 20):y + h + 20, max(0, x - 14):x + w + 14] = 0
# walls from contours of solid
cs, _ = cv2.findContours(solid, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
walls = []
for c in cs:
    if cv2.contourArea(c) < 300 and cv2.arcLength(c, True) < 120: continue
    p = cv2.approxPolyDP(c, a.eps, True).reshape(-1, 2)
    for i in range(len(p)):
        x0, y0 = p[i]; x1, y1 = p[(i + 1) % len(p)]
        if (x0, y0) == (x1, y1): continue
        # skip edges along the image border
        if (x0 <= 1 and x1 <= 1) or (y0 <= 1 and y1 <= 1) or (x0 >= W - 2 and x1 >= W - 2) or (y0 >= H - 2 and y1 >= H - 2): continue
        walls.append([int(x0), int(y0), int(x1), int(y1)])
s = a.scale
out = {"walls": [[round(c * s) for c in w] for w in walls], "doors": [[round(c * s) for c in d] for d in doors], "size": [round(W * s), round(H * s)]}
json.dump(out, open(a.out, "w"))
print(a.inp.split("/")[-1], len(walls), "walls", len(doors), "doors")
if a.debug:
    dbg = im.copy()
    dbg[solid > 0] = (dbg[solid > 0] * 0.4 + np.array([0, 0, 160]) * 0.6).astype(np.uint8)
    for x0, y0, x1, y1 in walls: cv2.line(dbg, (x0, y0), (x1, y1), (0, 255, 255), 3)
    for x0, y0, x1, y1 in doors: cv2.line(dbg, (x0, y0), (x1, y1), (255, 0, 255), 7)
    cv2.imwrite(a.debug, dbg)
