#!/usr/bin/env python3
"""Wordless rescue: tiny hamster hauling a giant croissant. Pure stdlib."""
import math, os, struct, zlib

W = H = 1024
px = bytearray(W * H * 3)

def rect(x0, y0, x1, y1, c):
    x0, x1 = max(0, x0), min(W, x1)
    row = bytes(c) * max(0, x1 - x0)
    for y in range(max(0, y0), min(H, y1)):
        i = (y * W + x0) * 3
        px[i:i+len(row)] = row

def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy-ry), int(cy+ry)+1):
        if not 0 <= y < H: continue
        t = (y-cy)/ry
        if abs(t) > 1: continue
        dx = int(rx * math.sqrt(1-t*t))
        rect(int(cx-dx), y, int(cx+dx)+1, y+1, c)

def circle(cx, cy, r, c): ellipse(cx, cy, r, r, c)

def line(x0, y0, x1, y1, w, c):
    steps = max(abs(x1-x0), abs(y1-y0), 1)
    for s in range(steps+1):
        t = s/steps
        circle(int(x0+(x1-x0)*t), int(y0+(y1-y0)*t), max(1, w//2), c)

def poly(pts, c):
    ys = [p[1] for p in pts]
    for y in range(min(ys), max(ys)+1):
        xs = []
        for i in range(len(pts)):
            x0, y0 = pts[i]; x1, y1 = pts[(i+1) % len(pts)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(int(x0 + (y-y0)*(x1-x0)/(y1-y0)))
        xs.sort()
        for i in range(0, len(xs)-1, 2):
            rect(xs[i], y, xs[i+1]+1, y+1, c)

def blend_ellipse(cx, cy, rx, ry, c, a):
    for y in range(int(cy-ry), int(cy+ry)+1):
        if not 0 <= y < H: continue
        t = (y-cy)/ry
        if abs(t) > 1: continue
        dx = int(rx * math.sqrt(1-t*t))
        for x in range(max(0, int(cx-dx)), min(W, int(cx+dx)+1)):
            i = (y*W+x)*3
            for k in range(3):
                px[i+k] = int(px[i+k]*(1-a) + c[k]*a)

def draw():
    # kitchen wall: warm cream with tile grid
    rect(0, 0, W, 640, (238, 226, 198))
    for x in range(0, W, 128): rect(x, 0, x+4, 640, (216, 200, 168))
    for y in range(0, 640, 128): rect(0, y, W, y+4, (216, 200, 168))
    # hanging cabinets top
    rect(40, 36, 470, 250, (96, 128, 112))
    rect(560, 36, 984, 250, (96, 128, 112))
    for (x0, x1) in [(64, 236), (260, 446), (584, 756), (780, 960)]:
        rect(x0, 60, x1, 226, (112, 146, 128))
        circle((x0+x1)//2, 200, 9, (66, 52, 36))
    # window glow between cabinets
    rect(478, 36, 552, 250, (255, 240, 190))
    # shelf with jars (shapes only)
    rect(90, 400, 420, 416, (140, 96, 58))
    for (x, w, h, c) in [(120, 56, 84, (214, 120, 70)), (200, 48, 64, (120, 168, 150)),
                         (272, 60, 92, (226, 178, 92)), (352, 44, 58, (176, 96, 96))]:
        rect(x, 400-h, x+w, 400, c); rect(x-4, 400-h-14, x+w+4, 400-h, (90, 64, 44))
    # countertop
    rect(0, 640, W, 700, (176, 128, 84))
    rect(0, 700, W, H, (146, 100, 62))
    for i in range(6): rect(0, 716+i*54, W, 720+i*54, (124, 82, 50))
    rect(0, 636, W, 646, (204, 158, 106))
    # soft shadows
    blend_ellipse(268, 872, 190, 40, (70, 44, 26), 0.40)
    blend_ellipse(720, 880, 300, 48, (70, 44, 26), 0.40)

    # ---- giant croissant (right): overlapping golden segments on an arc ----
    segs = [  # cx, cy, rx, ry, color
        (492, 760, 62, 58, (196, 124, 52)),
        (566, 716, 92, 86, (214, 142, 58)),
        (668, 692, 118, 108, (228, 158, 66)),
        (786, 700, 112, 102, (222, 150, 60)),
        (884, 748, 84, 78, (206, 132, 54)),
        (946, 812, 52, 46, (188, 116, 48)),
    ]
    for (cx, cy, rx, ry, c) in segs:
        ellipse(cx, cy, rx, ry, (160, 92, 38))       # baked outline
        ellipse(cx, cy-6, rx-10, ry-10, c)
        # soft sheen along the top curve of each segment
        ellipse(cx-int(rx*0.18), cy-int(ry*0.52), int(rx*0.42), int(ry*0.20), (246, 196, 110))
        ellipse(cx+int(rx*0.30), cy+int(ry*0.42), int(rx*0.38), int(ry*0.22), (198, 124, 52))
    # segment creases: short curved seams, not straight drum lines
    for (x, y0, y1) in [(528, 690, 792), (622, 632, 780), (732, 620, 788), (842, 648, 792), (922, 716, 830)]:
        line(x, y0, x-26, (y0+y1)//2, 10, (164, 96, 40))
        line(x-26, (y0+y1)//2, x-8, y1, 10, (164, 96, 40))
    # flaky layers: thin arcs hugging segment tops
    for (x, y, rx, ry) in [(668, 622, 56, 14), (786, 632, 50, 13), (566, 656, 38, 11), (884, 692, 34, 10)]:
        ellipse(x, y, rx, ry, (250, 210, 132))

    # ---- rope: from hamster paws, wrapped around croissant's near tip ----
    line(352, 700, 500, 742, 13, (150, 108, 62))
    line(352, 700, 500, 742, 6, (196, 156, 96))
    for t in range(0, 11):  # rope twist ticks
        x = 366 + t*13; y = 704 + t*4
        line(x, y-7, x+8, y+7, 4, (120, 84, 46))
    # rope wraps twice around the croissant's near tip
    for dx in (0, 22):
        line(478+dx, 700, 462+dx, 812, 11, (150, 108, 62))
        line(478+dx, 700, 462+dx, 812, 5, (196, 156, 96))

    # ---- hamster (left), leaning back, hauling with all its might ----
    # feet braced forward
    ellipse(330, 866, 52, 24, (244, 196, 168))
    ellipse(214, 872, 48, 22, (244, 196, 168))
    for dx in (-26, 0, 26):
        circle(330+dx, 852, 11, (250, 214, 188)); circle(214+dx, 858, 10, (250, 214, 188))
    # body leaning left
    ellipse(252, 742, 128, 132, (216, 150, 92))
    ellipse(252, 742, 128, 132, (216, 150, 92))
    ellipse(282, 778, 88, 92, (250, 228, 196))        # belly
    ellipse(196, 668, 74, 78, (228, 168, 108))        # back shading mass
    # head
    circle(268, 592, 96, (232, 172, 110))
    circle(196, 522, 38, (216, 150, 92)); circle(196, 522, 20, (246, 196, 178))  # ear L
    circle(330, 514, 36, (216, 150, 92)); circle(330, 514, 19, (246, 196, 178))  # ear R
    ellipse(300, 636, 72, 56, (252, 236, 210))        # muzzle / cheek pouch
    circle(352, 614, 15, (226, 120, 128))             # nose
    circle(300, 574, 17, (38, 30, 26))                # eye (squeezed effort)
    circle(306, 568, 6, (255, 255, 255))
    line(268, 540, 322, 528, 9, (150, 96, 54))        # determined brow
    ellipse(238, 628, 30, 20, (244, 170, 150))        # blush cheek
    line(330, 648, 306, 664, 6, (170, 110, 90))       # mouth strain
    rect(318, 650, 334, 672, (255, 255, 252))         # front tooth
    # arms stretched to the rope, paws gripping
    line(320, 712, 366, 698, 34, (216, 150, 92))
    line(306, 748, 358, 716, 30, (206, 140, 84))
    circle(362, 700, 24, (250, 214, 188))
    circle(356, 722, 21, (246, 204, 176))
    for dx in (-14, 0, 14):
        circle(362+dx, 684, 8, (252, 226, 200))
    # tail puff
    circle(132, 800, 30, (250, 236, 214))
    # effort motion arcs + sweat drops (shapes only)
    for (x, y, r) in [(150, 600, 44), (128, 668, 52)]:
        for a in range(120, 241, 12):
            circle(x+int(r*math.cos(math.radians(a))), y+int(r*math.sin(math.radians(a))), 6, (120, 170, 210))
    for (x, y) in [(392, 520), (430, 566), (180, 452)]:
        poly([(x, y-26), (x-14, y+12), (x+14, y+12)], (110, 190, 235))
        circle(x, y+10, 14, (110, 190, 235))

    # rescuer's red bandana across the hamster's head
    poly([(192, 530), (348, 508), (356, 542), (200, 566)], (198, 52, 56))
    poly([(192, 530), (146, 500), (164, 556)], (176, 42, 48))
    circle(192, 534, 14, (160, 36, 42))
    for (x, y) in [(238, 536), (282, 528), (322, 522)]:
        circle(x, y, 6, (250, 230, 220))
    # skid marks where braced feet are sliding
    for dy in (0, 14):
        line(238, 894+dy, 392, 890+dy, 5, (110, 72, 42))
    # a pat of butter melting on top of the croissant
    poly([(724, 586), (792, 574), (806, 606), (738, 620)], (252, 224, 130))
    poly([(738, 620), (806, 606), (806, 628), (738, 640)], (238, 198, 96))
    ellipse(772, 640, 34, 12, (252, 232, 150))
    # crumbs trail behind / around croissant + flour dust
    seed = 987654
    for _ in range(46):
        seed = (seed * 1103515245 + 12345) & 0x7fffffff
        x = 400 + seed % 600
        seed = (seed * 1103515245 + 12345) & 0x7fffffff
        y = 838 + seed % 130
        circle(x, y, 4 + seed % 8, (222, 164, 92) if seed % 3 else (250, 238, 216))
    for (x, y, r) in [(452, 884, 30), (640, 922, 38), (880, 900, 30)]:
        blend_ellipse(x, y, r, int(r*0.4), (252, 244, 226), 0.5)
    # drag scrape marks on counter
    for dy in (0, 18, 36):
        line(470, 884+dy, 760, 896+dy, 5, (118, 78, 46))

def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 6)) + chunk(b"IEND", b""))

def main():
    draw()
    data = png_bytes()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or ("/output" if os.path.isdir("/output") else os.getcwd())
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.png"), "wb") as f:
            f.write(data)
    except OSError:
        pass  # never fail the run on a read-only filesystem

if __name__ == "__main__":
    main()
