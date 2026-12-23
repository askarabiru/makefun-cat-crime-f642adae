"""Wordless cat crime scene PNG, stdlib only.

A proud orange cat sits beside an overturned flowerpot, soil spilled,
one paw still on the pot, paw prints leading away. No words anywhere.
Smug half-closed eyes sell it.
"""

import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, rgb):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(rgb)


def rect(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, rgb)


def ellipse(cx, cy, rx, ry, rgb):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, rgb)


def circle(cx, cy, r, rgb):
    ellipse(cx, cy, r, r, rgb)


def poly(points, rgb):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            for x in range(int(nodes[i]), int(nodes[i + 1]) + 1):
                put(x, y, rgb)


def thick(x0, y0, x1, y1, width, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        circle(x0 + (x1 - x0) * s // steps, y0 + (y1 - y0) * s // steps,
               width // 2, rgb)


def draw():
    rect(0, 0, W, H, (222, 236, 228))
    rect(0, 780, W, H, (176, 138, 96))
    rect(0, 780, W, 806, (196, 158, 112))
    # window with sun
    rect(660, 90, 940, 380, (140, 100, 64))
    rect(682, 112, 918, 358, (178, 222, 240))
    circle(845, 185, 42, (250, 208, 84))
    rect(792, 112, 808, 358, (140, 100, 64))
    rect(682, 228, 918, 244, (140, 100, 64))

    orange = (238, 150, 62)
    dark = (205, 112, 40)
    cream = (252, 232, 200)
    pink = (240, 160, 170)

    # tail curled around, tip up proud
    pts = [(250, 830), (150, 800), (120, 700), (165, 620)]
    for i in range(len(pts) - 1):
        thick(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 46, orange)
    circle(168, 612, 26, dark)
    # body upright, chest out
    ellipse(400, 650, 190, 215, orange)
    ellipse(400, 705, 118, 155, cream)
    ellipse(262, 800, 98, 72, orange)
    ellipse(538, 800, 98, 72, orange)
    rect(338, 670, 384, 850, orange)
    rect(420, 670, 466, 850, orange)
    ellipse(361, 856, 44, 21, cream)
    ellipse(443, 856, 44, 21, cream)
    for y in (545, 605, 665):
        thick(258, y, 325, y + 26, 16, dark)
        thick(542, y, 475, y + 26, 16, dark)
    # head, chin high, eyes half closed smug
    poly([(278, 340), (308, 198), (400, 292)], orange)
    poly([(522, 340), (492, 198), (400, 292)], orange)
    poly([(300, 314), (316, 236), (372, 288)], pink)
    poly([(500, 314), (484, 236), (428, 288)], pink)
    circle(400, 408, 168, orange)
    ellipse(400, 464, 108, 82, cream)
    for x in (350, 400, 450):
        thick(x, 262, x, 322, 15, dark)
    # smug half-closed eyes looking at viewer
    for cx in (335, 465):
        ellipse(cx, 405, 36, 30, (255, 255, 255))
        circle(cx, 412, 16, (52, 110, 64))
        circle(cx, 412, 8, (16, 16, 18))
        rect(cx - 38, 372, cx + 38, 398, orange)
        thick(cx - 38, 398, cx + 38, 398, 7, dark)
    poly([(385, 456), (415, 456), (400, 474)], pink)
    # smug smile
    for s in range(41):
        a = math.radians(20 + s * 3.5)
        circle(int(400 + 52 * math.cos(a)), int(478 + 30 * math.sin(a)), 5, (120, 70, 40))
    for dy in (-16, 0, 16):
        thick(312, 468 + dy, 198, 452 + dy * 2, 5, (245, 245, 245))
        thick(488, 468 + dy, 602, 452 + dy * 2, 5, (245, 245, 245))

    # soil spill
    soil = (92, 64, 42)
    ellipse(770, 868, 205, 44, soil)
    ellipse(655, 892, 95, 27, soil)
    for cx, cy, r in ((620, 845, 13), (925, 838, 15), (855, 912, 11), (715, 922, 10)):
        circle(cx, cy, r, soil)
    # overturned terracotta pot on its side, mouth right
    terra = (196, 96, 62)
    terra_dark = (158, 72, 46)
    poly([(688, 712), (852, 742), (842, 852), (678, 826)], terra)
    ellipse(848, 797, 36, 57, terra_dark)
    ellipse(848, 797, 25, 45, soil)
    ellipse(683, 769, 27, 59, terra_dark)
    poly([(740, 726), (776, 732), (770, 840), (734, 834)], (232, 150, 104))
    # plant flopped out of the mouth
    green = (72, 150, 78)
    for x1, y1 in ((950, 720), (975, 790), (940, 855), (905, 700)):
        thick(862, 797, x1, y1, 13, green)
        ellipse(x1, y1, 34, 20, green)
    circle(958, 748, 20, (240, 120, 150))
    # one front paw resting on the pot, caught in the act
    thick(520, 760, 665, 745, 52, orange)
    ellipse(678, 744, 40, 26, cream)
    for dx in (-18, 0, 18):
        thick(678 + dx, 726, 678 + dx, 744, 5, dark)
    # paw prints in soil leading away
    for cx, cy in ((600, 905), (520, 935), (435, 912)):
        ellipse(cx, cy, 20, 15, soil)
        for dx in (-20, -7, 7, 20):
            circle(cx + dx, cy - 20, 7, soil)


def png_bytes():
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def main():
    draw()
    data = png_bytes()
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output"):
        if directory and os.path.isdir(directory):
            with open(os.path.join(directory, "entry.png"), "wb") as fh:
                fh.write(data)
    print(f"entry.png {W}x{H} {len(data)} bytes")


if __name__ == "__main__":
    main()
