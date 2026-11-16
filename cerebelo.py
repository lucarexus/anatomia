from PIL import Image, ImageDraw, ImageFont
import math

S = 3
W, H = 1500, 1050
img = Image.new("RGB", (W * S, H * S), "white")
d = ImageDraw.Draw(img)

FONT_DIR = "/home/appuser/.local/lib/python3.12/site-packages/matplotlib/mpl-data/fonts/ttf/"

def F(name, size):
    return ImageFont.truetype(FONT_DIR + name, int(size * S))

f_lab = F("DejaVuSans.ttf", 27)
f_title = F("DejaVuSans-Bold.ttf", 46)
f_sub = F("DejaVuSans-Oblique.ttf", 26)

OUT = (63, 50, 39)
STEM = (217, 196, 168)
CORTEX = (165, 130, 107)
WM = (239, 227, 207)
WM_EDGE = (185, 160, 135)
VENT = (205, 223, 236)
PLEX = (196, 118, 106)
NUC = (122, 92, 74)
BUMP = (203, 182, 152)
AV = (150, 112, 90)
BLACK = (20, 20, 20)

def P(pts):
    return [(x * S, y * S) for x, y in pts]

def catmull(pts, n=22):
    res = []
    m = len(pts)
    for i in range(m):
        p0 = pts[(i - 1) % m]; p1 = pts[i]; p2 = pts[(i + 1) % m]; p3 = pts[(i + 2) % m]
        for j in range(n):
            t = j / n; t2 = t * t; t3 = t2 * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            res.append((x, y))
    return res

def blob(pts, fill, outline, width=4):
    d.polygon(P(catmull(pts)), fill=fill, outline=outline, width=int(width * S))

def ell(cx, cy, rx, ry, fill, outline, width=3):
    d.ellipse([ (cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S ],
              fill=fill, outline=outline, width=int(width * S))

def poly(pts, fill, outline, width=2):
    d.polygon(P(pts), fill=fill, outline=outline, width=int(width * S))

def line(pts, fill, width):
    d.line(P(pts), fill=fill, width=int(width * S), joint="curve")

# ---------------- anatomy ----------------
brainstem = [
    (640, 255), (700, 248), (745, 255), (768, 300), (778, 318), (766, 338),
    (780, 360), (768, 388), (757, 428), (748, 470), (750, 520), (740, 570),
    (744, 608), (752, 650), (760, 700), (748, 755), (740, 790), (700, 792),
    (686, 742), (670, 690), (638, 640), (570, 600), (536, 540), (546, 480),
    (592, 440), (626, 410), (616, 368), (630, 330), (634, 290),
]
blob(brainstem, STEM, OUT, 4)

ell(770, 312, 23, 17, BUMP, OUT, 3)
ell(776, 366, 21, 15, BUMP, OUT, 3)
ell(543, 470, 24, 22, STEM, OUT, 3)

cerebellum = [
    (900, 272), (975, 248), (1058, 278), (1116, 352), (1132, 455), (1120, 560),
    (1068, 645), (985, 690), (895, 672), (832, 612), (802, 540), (798, 458),
    (822, 378), (858, 312),
]
blob(cerebellum, CORTEX, OUT, 4)

white = [
    (915, 308), (982, 290), (1048, 325), (1090, 390), (1102, 468), (1090, 548),
    (1046, 616), (978, 652), (908, 636), (856, 588), (830, 528), (826, 462),
    (846, 398), (874, 342),
]
blob(white, WM, WM_EDGE, 2)

line([(828, 438), (900, 398), (980, 382), (1060, 392), (1100, 412)], OUT, 6)

arbor = [
    [(975, 648), (962, 600), (955, 532)],
    [(955, 532), (915, 470), (888, 440)],
    [(888, 440), (868, 408)],
    [(955, 532), (938, 455), (928, 395)],
    [(955, 532), (1005, 470), (1032, 438)],
    [(1032, 438), (1058, 398)],
    [(955, 532), (1022, 540), (1062, 558)],
    [(955, 532), (972, 600), (988, 632)],
]
for seg in arbor:
    line(seg, AV, 7)

d.arc([915 * S, 495 * S, 1015 * S, 585 * S], start=200, end=160, fill=NUC, width=int(17 * S))

ventricle = [(733, 418), (768, 468), (786, 540), (778, 600), (742, 618), (740, 568), (746, 500), (736, 452)]
blob(ventricle, VENT, OUT, 3)

poly([(690, 296), (712, 296), (748, 416), (724, 428)], VENT, OUT, 2)

plexus = [(752, 545), (762, 532), (772, 545), (770, 575), (760, 592), (752, 575)]
blob(plexus, PLEX, OUT, 2)
line([(757, 542), (759, 585)], (150, 70, 60), 2)
line([(766, 540), (768, 582)], (150, 70, 60), 2)

ell(855, 665, 34, 22, CORTEX, OUT, 3)

# ---------------- labels ----------------
def leader(pts):
    line(pts, BLACK, 3)
    tx, ty = pts[-1]
    r = 5
    d.ellipse([(tx - r) * S, (ty - r) * S, (tx + r) * S, (ty + r) * S], fill=BLACK)

def label_left(text_lines, y, target):
    if isinstance(text_lines, str):
        text_lines = [text_lines]
    line_h = 36
    y0 = y - (len(text_lines) - 1) * line_h / 2
    for i, t in enumerate(text_lines):
        w = d.textlength(t, font=f_lab) / S
        d.text(((340 - w) * S, (y0 + i * line_h - 16) * S), t, font=f_lab, fill=BLACK)
    leader([(348, y), target])

def label_right(text_lines, y, target, elbow=None):
    if isinstance(text_lines, str):
        text_lines = [text_lines]
    line_h = 36
    y0 = y - (len(text_lines) - 1) * line_h / 2
    for i, t in enumerate(text_lines):
        d.text((1170 * S, (y0 + i * line_h - 16) * S), t, font=f_lab, fill=BLACK)
    if elbow:
        leader([(1162, y)] + list(elbow) + [target])
    else:
        leader([(1162, y), target])

label_left("Mesencéfalo", 230, (665, 288))
label_left("Corpos quadrigémeos", 340, (776, 316))
label_left(["Aqueduto", "mesencefálico"], 445, (711, 362))
label_left("Corpo mamilar", 560, (540, 472))
label_left("Protuberância", 650, (582, 520))
label_left("Bulbo raquidiano", 760, (688, 700))

label_right("Córtex cerebeloso", 230, (1005, 290))
label_right("Lobo anterior", 330, (872, 375))
label_right("Árvore da vida", 430, (952, 458))
label_right("Núcleo cerebeloso", 530, (1000, 570))
label_right("Lobo posterior", 630, (1078, 600))
label_right(["Plexo coroideu do", "IV ventrículo"], 765, (766, 560), elbow=[(840, 765)])

t = "Lobo flóculo-nodular"
tw = d.textlength(t, font=f_lab) / S
d.text(((690 - tw / 2) * S, (940) * S), t, font=f_lab, fill=BLACK)
leader([(690, 968), (843, 672)])

title = "Anatomia do Cerebelo"
tw = d.textlength(title, font=f_title) / S
d.text(((750 - tw / 2) * S, 45 * S), title, font=f_title, fill=BLACK)
sub = "Corte sagital"
tw = d.textlength(sub, font=f_sub) / S
d.text(((750 - tw / 2) * S, 112 * S), sub, font=f_sub, fill=(110, 100, 90))

img = img.resize((W, H), Image.LANCZOS)
img.save("/workspace/cerebelo_pt-PT.png")
print("saved", img.size)
