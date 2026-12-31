"""Build data/scenes.json and maps/*.webp for Scourge of the Slave Lords.
Usage: python3 tools/build_scenes.py [--no-images]"""
import json, os, sys, shutil
import cv2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import uid
from maps_cfg import MAPS
cv2.setNumThreads(1)
MID = "frpg1e-slave-lords"
images = "--no-images" not in sys.argv
pages = json.load(open(f"{ROOT}/data/ids.json"))["pages"]

def Q(label, sx, sy, ref): return (label, sx * 70 + 35, sy * 70 + 35, ref)
def R(scene, pts): return [Q(l, x, y, f"{scene}|{k}") for l, k, x, y in pts]

PINS = {}
# A1 temple (from the encounter key image, source pixels)
T = [("7", "7", 492, 242), ("11", "11", 2712, 631), ("12a", "12", 2853, 980), ("12b", "12", 3097, 850), ("8", "8", 424, 1143), ("13", "13", 2939, 1302),
     ("16b", "16", 1764, 1587), ("6", "6", 265, 1784), ("5b", "5", 732, 1794), ("16c", "16", 2396, 1607), ("16a", "16", 2099, 1968), ("5a", "5", 593, 2197),
     ("14", "14", 2945, 2018), ("15", "15", 3204, 2046), ("4", "4", 333, 2365), ("9", "9", 1310, 2491), ("17", "17", 2104, 2912), ("3", "3", 435, 3091),
     ("2", "2", 941, 3559), ("10", "10", 1239, 3703), ("18", "18", 2104, 3637), ("1b", "1", 594, 3880), ("1a", "1", 616, 4000), ("19", "19", 2104, 4023)]
PINS["a1temple"] = [(l, x - 40, y, f"a1temple|{k}") for l, k, x, y in T] + [("Temple", 1700, 300, "ch3|3.0")]
PINS["a1templeb"] = PINS["a1temple"]; PINS["a1templec"] = PINS["a1temple"]
S = [("19c", "19", 2546, 213), ("18a", "18", 2112, 416), ("18b", "18", 2555, 559), ("20", "20", 3280, 457), ("21", "21", 3760, 462), ("19c", "19", 2543, 875),
     ("19b", "19", 2504, 1111), ("17", "17", 922, 1329), ("19a", "19", 2195, 1274), ("19b", "19", 2515, 1415), ("7", "7", 5909, 1582), ("10a", "10", 2424, 2044),
     ("10b", "10", 2781, 2013), ("16a", "16", 472, 2350), ("16b", "16", 1249, 2369), ("8a", "8", 5312, 2279), ("15", "15", 896, 2501), ("8a", "8", 5205, 2522),
     ("6", "6", 6050, 2446), ("8a", "8", 4470, 2690), ("5", "5", 4714, 2727), ("8b", "8", 5729, 2673), ("15b", "15", 561, 2937), ("8", "8", 4318, 2828),
     ("8a", "8", 5697, 2907), ("15a", "15", 186, 3021), ("14", "14", 556, 3292), ("13", "13", 941, 3308), ("9a", "9", 2818, 3280), ("9", "9", 3190, 3249),
     ("4", "4", 4877, 3358), ("11", "11", 2345, 3638), ("2", "2", 4773, 3894), ("12", "12", 1056, 4004), ("3", "3", 5163, 4342), ("1", "1", 5563, 4215)]
PINS["a1sewer"] = [(l, x - 50, y, f"a1sewer|{k}") for l, k, x, y in S] + [("Sewers", 300, 300, "a1sewer|0")]
F = "a2fort"
PINS["a2fort"] = R(F, [("3", "3", 25.2, 4), ("4", "4", 33.5, 7.5), ("2", "2", 16, 9.3), ("5", "5", 25, 12), ("6", "6", 25.2, 19), ("7", "7", 19, 19), ("7b", "7", 33, 23.5),
    ("12", "12", 25, 27), ("13", "13", 25, 40), ("14", "14", 25, 50.5), ("15", "15", 11, 49), ("16", "16", 12, 40), ("17", "17", 40, 47), ("18", "18", 36, 36),
    ("19", "19", 42, 52), ("20", "20", 40, 65), ("21", "21", 33.5, 57), ("22", "22", 36.5, 57), ("23", "23", 36.5, 61), ("24", "24", 42, 73), ("25", "25", 24, 72),
    ("26", "26", 10.5, 74.5), ("27", "27", 10.5, 70.5), ("28", "28", 10, 64), ("29", "29", 10, 59.5), ("30", "30", 17.5, 60), ("31", "31", 10.5, 55), ("32", "32", 10.5, 52),
    ("33", "33", 18, 56), ("35", "35", 24, 63), ("36", "36", 21.5, 55), ("37", "37", 27, 55), ("38", "38", 29.5, 67), ("39", "39", 16.5, 66), ("11", "11", 7, 40)]) + [Q("Stockade", 25, 30, "ch5|5.1")]
PINS["a2fort2"] = R(F, [("8", "8", 25.5, 20), ("2", "2", 25.5, 6), ("11", "11", 7.5, 40), ("34", "34", 26, 55)])
PINS["a2fort3"] = R(F, [("9", "9", 25.5, 20), ("1", "1", 25.5, 6), ("11", "11", 7.5, 40)])
PINS["a2fort4"] = R(F, [("10a", "10", 19, 20), ("10b", "10", 33, 20), ("1", "1", 25.5, 6), ("11", "11", 7.5, 40)])
PINS["a2gate2"] = R(F, [("8b", "8", 14, 4), ("8c", "8", 28.5, 4), ("8", "8", 21, 4), ("8d", "8", 3, 4), ("8d", "8", 39, 4)])
PINS["a2gate3"] = R(F, [("9b", "9", 14, 5), ("9c", "9", 28.5, 5), ("9a", "9", 5, 2), ("9a", "9", 37, 2)])
PINS["a2gate4"] = R(F, [("10a", "10", 14, 5), ("10b", "10", 28.5, 5), ("9a", "9", 5, 2)])
PINS["a2curtain2"] = R(F, [("2", "2", 15, 4), ("2a", "2", 3, 4), ("2f", "2", 27, 4)])
PINS["a2curtain3"] = R(F, [("1", "1", 15, 4)])
PINS["a2area34"] = R(F, [("34", "34", 7, 11)])
D = "a2dungeon"
PINS["a2dungeon"] = R(D, [(str(n), str(n), x, y) for n, x, y in [(1, 75, 57), (2, 72, 48), (3, 66, 38), (4, 57.5, 36), (5, 61, 34), (6, 61, 30.5), (7, 65, 28.5), (8, 72, 21),
    (9, 62, 9), (10, 54, 15), (11, 52, 9), (12, 50, 25), (13, 46, 31), (14, 55, 49), (15, 56, 56), (16, 45, 60), (17, 50, 64), (18, 40, 68), (19, 30, 48), (20, 45, 46),
    (21, 37, 42), (22, 38, 30), (23, 31, 30), (24, 30, 36), (25, 38, 13), (26, 29, 13), (27, 26, 19), (28, 21, 28), (29, 30, 40), (30, 18, 40), (31, 11, 38), (32, 5, 32),
    (33, 5, 45), (34, 10, 45), (35, 15, 51), (36, 12, 58), (37, 25, 50), (38, 17, 62), (39, 12, 82)]] + [("9", "9", 60, 15), ("28", "28", 10, 10)]) + [Q("Dungeon", 3, 3, "a2dungeon|0")]
C = "a3caves"
PINS["a3caves"] = R(C, [("A", "A", 33, 86), ("B", "B", 12, 85), ("B", "B", 14, 56), ("1", "2", 6, 46), ("A1", "A1", 17, 38), ("2", "2", 24, 23), ("3", "3", 36, 9),
    ("4", "4", 47, 81), ("5", "5", 27, 43), ("6", "6", 36, 40), ("7", "7", 36, 24), ("8", "8", 57, 52), ("9", "9", 58, 15)]) + [Q("Caves", 2, 2, "a3caves|0")]
cityB = {1: (517, 160), 3: (513, 650), 4: (556, 770), 5: (556, 857), 6: (556, 924), 7: (556, 970), 8: (627, 1067), 9: (620, 1109), 10: (729, 1112), 11: (733, 1041),
    12: (743, 985), 13: (753, 900), 14: (758, 817), 15: (728, 722), 16: (828, 722), 17: (965, 714), 18: (962, 782), 19: (962, 839), 20: (965, 918), 21: (969, 976),
    22: (966, 1036), 23: (970, 1078), 24: (872, 1096), 25: (59, 690), 26: (57, 763), 27: (55, 844), 28: (53, 929), 29: (55, 1004), 30: (53, 1068), 31: (147, 1007),
    32: (210, 850), 33: (247, 694), 34: (470, 788), 35: (466, 891), 36: (466, 1028), 37: (466, 1101), 38: (306, 1100), 39: (215, 1098), 40: (252, 1005),
    41: (348, 1007), 42: (326, 1057), 43: (62, 247), 44: (60, 424), 45: (57, 584), 46: (160, 586), 47: (256, 588), 48: (202, 427), 49: (398, 354), 50: (389, 477),
    51: (558, 208), 52: (556, 394), 53: (555, 524), 54: (659, 610), 55: (720, 610), 56: (761, 610), 57: (806, 611), 58: (856, 613), 59: (770, 398), 60: (729, 200),
    61: (779, 200), 62: (878, 202), 63: (974, 216), 64: (973, 328), 65: (970, 450), 66: (976, 524), 67: (937, 526), 68: (933, 563)}
ALIAS = {46: 45, 47: 45, 50: 49}
city = [(str(n), x / 1033 * 8400, (y - 130) / 1035 * 8750, f"a3city|{ALIAS.get(n, n)}") for n, (x, y) in cityB.items()]
city += [("2", x, y, "a3city|2") for x, y in ((330, 330), (8070, 330), (330, 8420), (8070, 8420))]
city += [("Suderham", 4200, 5200, "ch7|7.3"), ("Encounters", 4200, 5500, "ch7|7.4")]
PINS["a3city"] = city; PINS["a3cityroof"] = city
K = "a3catacombs"
PINS["a3catacombs"] = R(K, [("1", "1", 52, 44), ("2", "2", 40, 51), ("3", "3", 42, 70), ("4", "4", 25, 76), ("5", "5", 15, 52), ("5c", "5", 16, 56), ("6", "6", 24, 31),
    ("7", "7", 16, 12), ("8", "8", 19, 4), ("9", "9", 52, 7)]) + [Q("Catacombs", 52, 52, "a3catacombs|0")]
def isl(bx, by): return 26.5 + (bx - 405) * 0.105, 16 + (by - 180) * 0.108
ISL = [("A", 722, 318), ("B", 636, 225), ("C", 575, 268), ("D", 549, 317), ("E", 469, 347), ("F", 523, 162), ("G", 514, 138), ("H", 548, 111), ("J", 533, 62), ("K", 455, 235),
       ("L", 343, 222), ("L", 357, 338), ("L", 405, 380), ("L", 498, 421), ("L", 607, 421), ("L", 670, 507)]
PINS["a4island"] = [Q(l, *isl(x, y), f"a4island|{l}") for l, x, y in ISL] + [Q("Exit 10", *isl(712, 375), "a4dungeons|10"), Q("Exit 19", *isl(590, 363), "a4dungeons|19"),
    Q("Exit 21", *isl(505, 380), "a4dungeons|21"), Q("Island", 5, 5, "ch9|9.1"), Q("Leaving", 5, 8, "ch9|9.2")]
PINS["a3island"] = [Q("Suderham", *isl(455, 235), "ch7|7.3"), Q("ScumSlum", *isl(514, 138), "ch7|7.2"), Q("Aerie", 5, 5, "ch7|7.2")]
PINS["a4docks"] = [Q("H", 12, 8, "a4island|H"), Q("J", 40, 30, "a4island|J"), Q("G", 8, 48, "a4island|G")]
PINS["a4waterdragon"] = [Q("H", 23, 10, "a4island|H")]
PINS["a3tavern"] = [Q("Broken Rudder", 10, 10, "ch1|1.19")]
PINS["a3warehouse"] = [Q("Highport", 10, 10, "ch2|2.1")]
for k, a in (("a4area6", "6"), ("a4area10", "10"), ("a4area11", "11"), ("a4area16", "16"), ("a4area21", "21")):
    PINS[k] = [Q(a, 3, 3, f"a4dungeons|{a}")]
L = "a4dungeons"
DUN = [(str(n), x, y) for n, x, y in [(1, 95.4, 88.8), (2, 105, 81), (3, 127, 90), (4, 126, 117), (5, 93, 122), (6, 50, 163), (7, 126, 179), (8, 140, 217), (9, 86, 195),
       (10, 88, 222), (11, 45, 98), (12, 45, 57), (13, 15, 58), (14, 21, 79), (15, 78, 35), (16, 28, 18), (17, 113, 70), (18, 133, 55), (19, 147, 45), (20, 97, 30), (21, 145, 14)]]
PINS[L] = R(L, [(n, n, x, y) for n, x, y in DUN]) + [Q("Labyrinth", 3, 2, "ch8|8.1")]

EXTRA = {  # hand-placed walls/doors in source pixels
 "a1temple": [((490, 3905, 565, 3905), "secret"), ((490, 4048, 565, 4048), "secret")],
 "a3city": [((346, 360, 3985, 360), "wall"), ((4270, 360, 8062, 360), "wall"), ((3985, 360, 4270, 360), "door"), ((8062, 360, 8062, 8400), "wall"),
            ((346, 360, 346, 8400), "wall"), ((346, 8400, 4130, 8400), "wall"), ((4400, 8400, 8062, 8400), "wall"), ((4130, 8400, 4400, 8400), "door")],
}
EXTRA["a1templeb"] = EXTRA["a1temple"]; EXTRA["a1templec"] = EXTRA["a1temple"]; EXTRA["a3cityroof"] = EXTRA["a3city"]
TH = {"light": None, "sight": None, "sound": None, "attenuation": False}
def W(**k): return {"light": 20, "move": 20, "sight": 20, "sound": 20, "dir": 0, "door": 0, "ds": 0, "threshold": dict(TH), **k}
KIND = {"wall": {}, "door": dict(door=1), "secret": dict(door=2), "locked": dict(door=1, ds=2), "bars": dict(light=0, sight=0, sound=0)}
os.makedirs(f"{ROOT}/maps", exist_ok=True)
FOLDER = {"a1": "A1: Slave Pits of the Undercity", "a2": "A2: Secret of the Slavers' Stockade", "a3": "A3: Assault on the Aerie of the Slave Lords", "a4": "A4: In the Dungeons of the Slave Lords"}
out, report = [], []

def clip(c, y0, y1):
    x0_, ya, x1_, yb = c
    if (ya < y0 and yb < y0) or (ya >= y1 and yb >= y1): return None
    if ya == yb: return c
    def at(y): return x0_ + (x1_ - x0_) * (y - ya) / (yb - ya)
    pts = [(x0_, ya), (x1_, yb)]
    pts = [(at(min(max(y, y0), y1 - 1)), min(max(y, y0), y1 - 1)) for _, y in pts]
    return [round(pts[0][0]), round(pts[0][1]), round(pts[1][0]), round(pts[1][1])]

def scene(key, name, img_src, scale, dist, wallkey, pins, crop=None, sort=0):
    """crop = (y0, y1) in source pixels."""
    if images:
        if scale == 1 and crop is None and img_src.endswith(".webp"):
            shutil.copy(img_src, f"{ROOT}/maps/{key}.webp")
        else:
            im = cv2.imread(img_src)
            if crop: im = im[crop[0]:crop[1]]
            if scale != 1: im = cv2.resize(im, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
            cv2.imwrite(f"{ROOT}/maps/{key}.webp", im, [cv2.IMWRITE_WEBP_QUALITY, 82])
            del im
    im = cv2.imread(f"{ROOT}/maps/{key}.webp", cv2.IMREAD_REDUCED_GRAYSCALE_8) if not images else None
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    Wd, H = Image.open(f"{ROOT}/maps/{key}.webp").size
    oy = crop[0] if crop else 0
    def S(c):
        if crop:
            c = clip(c, crop[0], crop[1])
            if c is None: return None
        return [round(c[0] * scale), round((c[1] - oy) * scale), round(c[2] * scale), round((c[3] - oy) * scale)]
    walls = []
    wf = f"{ROOT}/tools/walls/{wallkey}.json" if wallkey else None
    if wf and os.path.exists(wf):
        w = json.load(open(wf))
        for i, s in enumerate(w["walls"]):
            c = S(s)
            if c and c[:2] != c[2:]: walls.append(W(_id=uid("wall", key, str(i)), c=c))
        for i, s in enumerate(w["doors"]):
            c = S(s)
            if c and c[:2] != c[2:]: walls.append(W(_id=uid("door", key, str(i)), c=c, **KIND["door"]))
    for i, (c, k) in enumerate(EXTRA.get(key, [])):
        c = S(list(c))
        if c: walls.append(W(_id=uid("xdoor", key, str(i)), c=c, **KIND[k]))
    grid = round(70 * scale)
    notes = []
    snapimg = None
    if key.startswith(("a4dungeons", "a3caves", "a3catacombs", "a2dungeon")):
        g = cv2.imread(f"{ROOT}/maps/{key}.webp", cv2.IMREAD_GRAYSCALE)
        floor = (g > 40).astype("uint8")
        floor = cv2.erode(floor, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
        dist_, lab = cv2.distanceTransformWithLabels(1 - floor, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
        import numpy as np
        ys, xs = np.nonzero(floor)
        lut = np.zeros(lab.max() + 1, dtype=np.int64)
        lut[lab[ys, xs]] = ys * g.shape[1] + xs
        snapimg = (lab, lut, g.shape[1])
        del g
    for i, (label, x, y, ref) in enumerate(pins):
        if crop and not (crop[0] <= y < crop[1]): continue
        if ref not in pages: print("MISSING PAGE", key, label, ref); continue
        jid, pid, title = pages[ref]
        if snapimg:
            lab, lut, w_ = snapimg
            px, py = min(int(x * scale), lab.shape[1] - 1), min(int((y - oy) * scale), lab.shape[0] - 1)
            i_ = lut[lab[py, px]]; nx, ny = i_ % w_, i_ // w_
            x, y = nx / scale, ny / scale + oy
        notes.append({"_id": uid("note", key, str(i), label), "entryId": jid, "pageId": pid, "x": round(x * scale), "y": round((y - oy) * scale), "text": label,
                      "fontSize": 28, "iconSize": max(40, round(grid * 0.7)), "texture": {"src": "icons/svg/book.svg", "tint": "#ffb000"},
                      "textAnchor": 1, "global": False})
    lid = uid("level", key)
    outdoor = dist is None
    report.append(f"{key}: {Wd}x{H}, {len(walls)} walls/doors, {len(notes)} pins, grid {grid}px = {dist or 50} ft")
    return {"_id": uid("scene", key), "name": name, "folder": FOLDER[key[:2]], "navigation": False, "navName": "", "sort": sort,
            "width": Wd, "height": H, "padding": 0.1, "backgroundColor": "#000000",
            "levels": [{"_id": lid, "name": "Map", "sort": 0, "background": {"src": f"modules/{MID}/maps/{key}.webp"}}], "initialLevel": lid,
            "grid": {"type": 1, "size": grid, "distance": 50 if outdoor else dist, "units": "ft", "style": "solidLines", "thickness": 1, "color": "#000000", "alpha": 0.1},
            "tokenVision": not outdoor, "environment": {"globalLight": {"enabled": True}, "darknessLevel": 0},
            "walls": walls, "notes": notes, "flags": {MID: {"source": "color maps supplied by the user; walls and doors traced automatically and hand-checked; secret doors added by hand where placed"}}}

for n, (key, name, src, scale, ft, style) in enumerate(MAPS):
    wallkey = style if isinstance(style, str) else (key if isinstance(style, list) else None)
    if key == "a4dungeons":
        half = 7910
        out.append(scene("a4dungeons-n", name + " (North)", src, scale, ft, "a4dungeons", PINS[key], crop=(0, half), sort=n * 10))
        out.append(scene("a4dungeons-s", name + " (South)", src, scale, ft, "a4dungeons", PINS[key], crop=(half, 15820), sort=n * 10 + 1))
        continue
    out.append(scene(key, name, src, scale, ft, wallkey, PINS.get(key, []), sort=n * 10))
json.dump(out, open(f"{ROOT}/data/scenes.json", "w"), ensure_ascii=False)
print("\n".join(report))
