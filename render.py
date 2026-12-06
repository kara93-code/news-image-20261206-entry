#!/usr/bin/env python3
"""Sunday Globe front page for 6 December 2026 — dev renderer (Pillow).

Draws one 1024x1024 newspaper page from the STORIES table below.
No network, no wall clock: same input always gives the same PNG.
"""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(ROOT, "assets", "entry.png")

W, H = 1024, 1024
BG = (247, 242, 228)
NAVY = (20, 32, 54)
NAVY2 = (52, 68, 96)
CRIMSON = (178, 32, 22)
TEAL2 = (13, 105, 105)
AMBER = (190, 136, 28)
PALE2 = (232, 237, 242)
GROUND = (200, 210, 220)
RULE = (178, 170, 148)
WHITE = (255, 255, 255)
CREAM2 = (238, 232, 213)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
XB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
XS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(d, text, font, limit):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= limit or not cur:
            cur = trial
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para_block(d, x, y, text, font, colour, limit, step):
    for line in wrap_text(d, text, font, limit):
        d.text((x, y), line, font=font, fill=colour)
        y += step
    return y


def chip_tag(d, x, y, label, fg, bg):
    ft = fnt(XB, 12)
    w = int(d.textlength(label, font=ft)) + 12
    d.rounded_rectangle([x, y, x + w, y + 19], radius=3, fill=bg)
    d.text((x + 6, y + 3), label, font=ft, fill=fg)
    return w


NUMBERS = [
    ("1,146,474", "VOTERS, GAMBIA 5 DEC"),
    ("227,642", "VOTERS, N. CYPRUS TODAY"),
    ("50", "SEATS, N. CYPRUS ASSEMBLY"),
    ("5.5–3.5", "CHESS: SINDAROV LEADS"),
]

TODAY = [
    ("CHESS — GENEVA", "Game 10, 15:00 CET — needs 2 of 5",
     "Gukesh (white) must win; winless in 9.",
     "OFFICIAL — FIDE"),
    ("VIETNAM — HANOI", "Czech PM Babis arrives",
     "Official visit 6–9 Dec; trade and defence on the agenda.",
     "OFFICIAL — REUTERS"),
    ("SPORT — SALY", "Beach soccer final today",
     "Senegal, the hosts, face Morocco in the Africa Cup final.",
     "SCHEDULED — CAF"),
]

GRID = [
    ("SAT 5 DEC", "PAKISTAN", "Reko Diq raid: 8 dead",
     "Mine attack over; 8 dead, 14 hurt, ~1,000 staff evacuated. WHY: insurgency hits foreign investment.",
     "OFFICIAL"),
    ("SAT 5 DEC", "JUSTICE", "Fort Hood shooter executed",
     "US military firing squad executes Nidal Hasan (2009 attack). WHY: 17 years on, the case closes.",
     "OFFICIAL"),
    ("SAT 5 DEC", "DIPLOMACY", "Singapore–Malaysia deal done",
     "Wong + Anwar end retreat in Ipoh; joint statement 5 Dec. WHY: ties reset; SEZ plan slips to 2027.",
     "OFFICIAL"),
    ("SAT 5 DEC", "MARKETS", "Nvidia delays its 10-Q",
     "Quarterly report late; firm flags a material weakness. WHY: controls questioned mid-Huang crisis.",
     "OFFICIAL"),
    ("FRI 4 DEC", "CONFLICT", "F-16 down off Oman",
     "US jet falls; pilot rescued by a crewless boat. WHY: cause still probed; claims clash.",
     "OFFICIAL"),
    ("FRI 4 DEC", "USA", "Waltz named press secretary",
     "Trump picks UN envoy Mike Waltz from 1 Jan 2027. WHY: a Signal-scandal aide returns to the podium.",
     "OFFICIAL"),
    ("FRI 4 DEC", "MARKETS", "Bitcoin under $50,000",
     "Low ~$48,490; worst week since Nov 2022. WHY: crypto fear hits a record low 4/100.",
     "OFFICIAL"),
    ("FRI 4 DEC", "INDIA", "RBI lifts rate to 6%",
     "+50bp from 5.50%; Oct CPI 6.09% tops tolerance. WHY: inflation forces a hawkish turn.",
     "OFFICIAL"),
    ("FRI 4 DEC", "LEBANON", "Grenade wounds 3 soldiers",
     "Blast hits army patrol at Beirut airport. WHY: Hezbollah protests test the army.",
     "REPORT"),
    ("WED 2 DEC", "GAZA", "Rain floods refugee tents",
     "Downpours swamp shelters across the Strip. WHY: winter hits a displaced population.",
     "REPORT"),
    ("WED 2 DEC", "SPORT", "Hakimi & Chawinga honoured",
     "Named Africa's footballers of the year. WHY: a first for both winners' nations.",
     "REPORT"),
    ("FRI 4 DEC", "UKRAINE", "Moscow: 900+ drones downed",
     "Russian claim, no independent count. WHY: the air war's scale is asserted, not shown.",
     "CLAIM"),
]

OUTLINES = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-75, 73), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 32), (-85, 30), (-90, 29), (-97, 26), (-105, 22), (-110, 24),
     (-115, 30), (-125, 40), (-125, 49), (-135, 58), (-150, 60), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-22, 70), (-30, 76),
     (-45, 76), (-58, 70), (-58, 64)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, 0), (-40, -5), (-35, -10),
     (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -50),
     (-73, -53), (-70, -45), (-72, -35), (-75, -20), (-80, -10),
     (-82, 0), (-80, 8)],
    [(-17, 15), (-10, 5), (-5, 5), (5, 5), (10, 4), (15, 0), (12, -5),
     (13, -12), (18, -20), (20, -30), (28, -33), (35, -25), (40, -15),
     (42, -5), (45, 0), (50, 10), (45, 12), (40, 15), (35, 20), (32, 30),
     (20, 32), (10, 35), (0, 35), (-6, 33), (-10, 30), (-15, 25),
     (-17, 20)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 60), (20, 65), (25, 70), (30, 70), (40, 68), (45, 65),
     (40, 60), (35, 55), (30, 50), (28, 45), (23, 40), (20, 38),
     (15, 38), (10, 37), (5, 38), (0, 36), (-5, 36)],
    [(40, 68), (55, 70), (70, 72), (90, 75), (110, 76), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 58), (150, 50),
     (140, 45), (130, 40), (127, 38), (122, 32), (120, 25), (110, 20),
     (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 15),
     (75, 10), (72, 20), (65, 25), (60, 25), (55, 26), (50, 28),
     (48, 30), (45, 32), (42, 35), (40, 40), (38, 45), (35, 48),
     (32, 55), (35, 60), (40, 65)],
    [(113, -22), (114, -30), (118, -35), (125, -33), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -30),
     (150, -22), (146, -19), (142, -15), (140, -12), (135, -12),
     (130, -13), (125, -15), (120, -20), (115, -21)],
]

MARKS = [
    (1, -16.6, 13.5, "Banjul — Gambia count"),
    (2, 33.0, 35.2, "Nicosia — N. Cyprus votes"),
    (3, 6.1, 46.2, "Geneva — chess 5.5–3.5"),
    (4, 105.8, 21.0, "Hanoi — Babis visit"),
    (5, -17.0, 14.7, "Saly — beach final"),
    (6, 62.0, 29.0, "Reko Diq — 8 dead"),
    (7, -77.0, 38.9, "Washington — Waltz"),
    (8, 101.1, 4.6, "Ipoh — retreat ends"),
    (9, 54.4, 24.5, "Abu Dhabi — UAE×Greece"),
    (10, 35.5, 33.9, "Beirut — grenade"),
    (11, 77.2, 28.6, "New Delhi — RBI 6%"),
    (12, 34.5, 31.5, "Gaza — tents flooded"),
]
SHIFT = {2: (24.0, 42.0), 6: (70.0, 26.0), 8: (94.0, 1.0), 9: (56.0, 16.0),
         10: (42.0, 34.0), 11: (86.0, 36.0), 12: (30.0, 22.0)}


def project_xy(lon, lat, box):
    x0, y0, x1, y1 = box
    px = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    py = y0 + (85.0 - lat) / 145.0 * (y1 - y0)
    return (px, py)


def draw_header(d):
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.text((22, 16), "THE SUNDAY GLOBE", font=fnt(FB, 40), fill=WHITE)
    d.text((22, 62), "ONE DAY  •  ONE PAGE  •  THE WORLD'S NEWS",
           font=fnt(XB, 13), fill=(210, 176, 88))
    d.text((W - 22, 18), "6 DECEMBER 2026", font=fnt(FB, 26),
           fill=WHITE, anchor="ra")
    d.text((W - 22, 54), "SUNDAY  •  MORNING EDITION",
           font=fnt(XB, 13), fill=(210, 176, 88), anchor="ra")
    d.rectangle([0, 88, W, 92], fill=AMBER)


def draw_numbers(d):
    d.rectangle([0, 92, W, 146], fill=WHITE)
    cw = W / 4
    for i, (num, lab) in enumerate(NUMBERS):
        x = i * cw
        if i:
            d.line([x, 100, x, 138], fill=RULE, width=1)
        d.text((x + cw / 2, 96), num, font=fnt(FB, 24),
               fill=CRIMSON if i == 3 else NAVY, anchor="ma")
        d.text((x + cw / 2, 124), lab, font=fnt(XB, 11),
               fill=NAVY2, anchor="ma")
    d.line([0, 146, W, 146], fill=NAVY, width=2)


def draw_drum(d, cx, cy):
    d.rounded_rectangle([cx - 58, cy - 52, cx + 58, cy + 56], radius=10,
                        fill=TEAL2, outline=NAVY, width=2)
    d.ellipse([cx - 58, cy - 70, cx + 58, cy - 34], fill=(19, 140, 140),
              outline=NAVY, width=2)
    d.ellipse([cx - 30, cy - 64, cx + 30, cy - 42], fill=(8, 70, 70))
    for i, col in enumerate([(210, 176, 88), (178, 32, 22), (247, 242, 228)]):
        x = cx - 44 + i * 32
        d.rectangle([x, cy - 14, x + 24, cy + 10], fill=col, outline=NAVY)
        d.text((x + 12, cy - 12), str(i + 1), font=fnt(XB, 12),
               fill=NAVY, anchor="ma")
    d.polygon([(cx - 15, cy - 70), (cx + 15, cy - 70), (cx + 9, cy - 88),
               (cx - 9, cy - 88)], fill=AMBER, outline=NAVY)
    for mx, my, col in [(cx - 72, cy - 24, CRIMSON), (cx + 74, cy + 4, AMBER),
                        (cx - 78, cy + 30, (40, 90, 160))]:
        d.ellipse([mx - 10, my - 10, mx + 10, my + 10], fill=col,
                  outline=NAVY, width=2)
    d.text((cx, cy + 58), "ONE MARBLE, ONE VOTE", font=fnt(XB, 10),
           fill=NAVY2, anchor="ma")


def draw_ballot(d, cx, cy):
    d.rounded_rectangle([cx - 56, cy - 44, cx + 56, cy + 52], radius=8,
                        fill=(232, 237, 242), outline=NAVY, width=2)
    d.rectangle([cx - 56, cy - 44, cx + 56, cy - 18], fill=NAVY)
    d.text((cx, cy - 40), "BALLOT BOX", font=fnt(XB, 12), fill=WHITE,
           anchor="ma")
    d.rectangle([cx - 10, cy - 62, cx + 10, cy - 44], fill=WHITE,
                outline=NAVY, width=2)
    for i, col in enumerate([TEAL2, CRIMSON, AMBER]):
        x = cx - 42 + i * 30
        d.rectangle([x, cy + 2, x + 22, cy + 24], fill=col, outline=NAVY)
        d.text((x + 11, cy + 5), str(i + 1), font=fnt(XB, 12), fill=WHITE,
               anchor="ma")
    d.text((cx, cy + 56), "50 SEATS  •  26 TO GOVERN", font=fnt(XB, 10),
           fill=NAVY2, anchor="ma")


def draw_leads(d):
    d.rectangle([0, 146, W, 420], fill=BG)
    # --- Gambia, left ---
    d.text((22, 156), "LEAD  •  BANJUL  •  OFFICIAL — IEC GAMBIA",
           font=fnt(XB, 12), fill=CRIMSON)
    d.text((22, 174), "GAMBIA COUNTS", font=fnt(FB, 38), fill=NAVY)
    d.text((22, 214), "TONIGHT: NO WINNER YET", font=fnt(FB, 20), fill=NAVY)
    d.text((22, 240), "Marbles counted at 1,773 stations; result due Sunday night",
           font=fnt(FS, 14), fill=NAVY2)
    para_block(d, 22, 262,
               "Polls closed Saturday. Barrow seeks a third term against Darboe, 78, "
               "and Bensouda. Only 2.93% reported by Sat 20:16 GMT — the 37.9% / 24.2% "
               "figures are last month's pre-poll, NOT the count.",
               fnt(FS, 13), NAVY, 380, 16)
    draw_drum(d, 520, 300)
    d.rectangle([22, 368, 600, 400], fill=NAVY)
    d.text((34, 375), "WHY IT MATTERS: 10 years after Jammeh, Gambia judges a third term.",
           font=fnt(XB, 11), fill=WHITE)
    d.rectangle([22, 368, 600, 370], fill=AMBER)
    # reported bar
    d.rectangle([22, 404, 600, 408], fill=GROUND)
    d.rectangle([22, 404, 39, 408], fill=CRIMSON)
    d.text((22, 409), "REPORTED 2.93%  •  NO WINNER YET  •  1,146,474 VOTERS  •  7 CANDIDATES",
           font=fnt(XB, 10), fill=CRIMSON)
    d.line([620, 146, 620, 420], fill=NAVY, width=2)
    # --- N. Cyprus, right ---
    d.text((640, 156), "LEAD 2  •  NICOSIA  •  OFFICIAL — CNA",
           font=fnt(XB, 12), fill=CRIMSON)
    d.text((640, 174), "N. CYPRUS", font=fnt(FB, 34), fill=NAVY)
    d.text((640, 210), "VOTES TODAY", font=fnt(FB, 26), fill=NAVY)
    d.text((640, 240), "08:00–18:00  •  first joint vote",
           font=fnt(FS, 13), fill=NAVY2)
    para_block(d, 640, 262,
               "227,642 voters pick 50 MPs (26 for a majority) + 18 mayors. "
               "CTP polled near a lone majority; UBP second. Media silent "
               "till 19:00; results late tonight.",
               fnt(FS, 13), NAVY, 220, 16)
    draw_ballot(d, 922, 318)
    d.rectangle([640, 368, 1002, 400], fill=NAVY)
    d.text((652, 375), "WHY IT MATTERS: the vote shapes the government",
           font=fnt(XB, 11), fill=WHITE)
    d.text((652, 387), "before UN Cyprus talks on 10 Dec.",
           font=fnt(XB, 11), fill=WHITE)
    d.text((640, 409), "2022 SEATS: UBP 24  •  CTP 18  •  DP 3  •  HP 3  •  YDP 2",
           font=fnt(XB, 10), fill=CRIMSON)
    d.line([0, 420, W, 420], fill=NAVY, width=2)


def draw_today(d):
    d.rectangle([0, 420, W, 502], fill=CREAM2)
    d.text((22, 426), "TODAY — SUNDAY 6 DECEMBER", font=fnt(XB, 13), fill=NAVY)
    cw = (W - 44) / 3
    for i, (head, sub, body, src) in enumerate(TODAY):
        x = 22 + i * cw
        if i:
            d.line([x - 8, 448, x - 8, 496], fill=RULE, width=1)
        d.text((x, 448), head, font=fnt(XB, 12), fill=CRIMSON)
        d.text((x + cw - 8, 448), src, font=fnt(XB, 9), fill=TEAL2,
               anchor="ra")
        d.text((x, 466), sub, font=fnt(XB, 13), fill=NAVY)
        para_block(d, x, 482, body, fnt(XS, 11), NAVY2, cw - 16, 13)
    d.line([0, 502, W, 502], fill=NAVY, width=2)


def draw_world(d):
    d.rectangle([0, 502, W, 668], fill=PALE2)
    d.text((22, 508), "WHERE IT HAPPENED", font=fnt(XB, 14), fill=NAVY)
    d.text((W - 22, 508), "12 PLACES  •  SUN 6 DEC + EARLIER DAYS",
           font=fnt(XB, 11), fill=NAVY2, anchor="ra")
    box = (22, 528, W - 22, 624)
    d.rectangle(box, fill=(226, 233, 240), outline=RULE)
    for poly in OUTLINES:
        pts = [project_xy(lon, lat, box) for lon, lat in poly]
        d.polygon(pts, fill=GROUND, outline=NAVY2)
    for num, lon, lat, _lab in MARKS:
        tx, ty = project_xy(lon, lat, box)
        if num in SHIFT:
            px, py = project_xy(*SHIFT[num], box)
            d.line([tx, ty, px, py], fill=NAVY2, width=1)
            d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=NAVY)
        else:
            px, py = tx, ty
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=CRIMSON,
                  outline=WHITE, width=2)
        d.text((px, py - 7), str(num), font=fnt(XB, 11), fill=WHITE,
               anchor="ma")
    ft = fnt(XS, 11)
    colw = (W - 44) / 6
    for i, (_n, _lo, _la, lab) in enumerate(MARKS):
        cx = 22 + (i % 6) * colw
        cy = 630 + (i // 6) * 18
        d.text((cx, cy), "%d  %s" % (i + 1, lab), font=ft, fill=NAVY)
    d.line([0, 668, W, 668], fill=NAVY, width=2)


def draw_stories(d):
    d.rectangle([0, 668, W, 946], fill=BG)
    d.text((22, 674), "REPORTED THIS MORNING — EACH STORY LABELLED WITH ITS OWN DATE",
           font=fnt(XB, 13), fill=NAVY)
    d.text((W - 22, 674), "WHY IT MATTERS IN EVERY CELL",
           font=fnt(XB, 11), fill=NAVY2, anchor="ra")
    cw = (W - 44 - 3 * 10) / 4
    ch = 82
    for i, (day, beat, head, body, src) in enumerate(GRID):
        cx = 22 + (i % 4) * (cw + 10)
        cy = 694 + (i // 4) * (ch + 8)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=WHITE, outline=RULE)
        d.text((cx + 8, cy + 5), "%s  •  %s" % (day, beat),
               font=fnt(XB, 10), fill=CRIMSON)
        chip_tag(d, cx + cw - 72, cy + 4, src, WHITE,
                 TEAL2 if src == "OFFICIAL" else
                 (CRIMSON if src == "CLAIM" else AMBER))
        d.text((cx + 8, cy + 24), head, font=fnt(XB, 12), fill=NAVY)
        para_block(d, cx + 8, cy + 42, body, fnt(XS, 10), NAVY2, cw - 16, 12)
    d.line([0, 946, W, 946], fill=NAVY, width=2)


def draw_bottom(d):
    d.rectangle([0, 946, W, H], fill=NAVY)
    d.text((22, 952),
           "ALSO SAT 5 DEC:  UAE hosts Greece PM  •  King Philippe ends Lebanon visit  •  World Soil Day  •  EU observers in Banjul  •  IRGC boat claim (CLAIM)",
           font=fnt(XB, 10), fill=(210, 176, 88))
    d.text((22, 970),
           "ALSO FRI 4 DEC:  Ressa testifies  •  Game 9 drawn  •  Taliban deny  •  Modi protests grow  •  WED 2 DEC:  Newcastle 2–1 Man Utd  •  Barcelona 2–1 Atlético",
           font=fnt(XB, 10), fill=(210, 176, 88))
    d.text((22, 988),
           "DATE CHECK — NOT 6 DEC:  Gambia vote 5 Dec  •  Singapore–Malaysia retreat 4–5 Dec  •  Bitcoin <$50k 4 Dec  •  RBI 4 Dec  •  Sarov blast 3 Dec  •  Rajya Sabha 3 Dec  •  Buffett / Caine 1 Dec",
           font=fnt(XS, 10), fill=WHITE)
    d.text((22, 1004),
           "Sources: IEC Gambia  •  CNA / Levant Files  •  FIDE  •  Reuters  •  CNN / AP  •  CENTCOM  •  WSJ  •  RBI  •  CAF  •  Morning edition, verified 07:42 WIB.",
           font=fnt(XS, 11), fill=(178, 188, 204))


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    draw_header(d)
    draw_numbers(d)
    draw_leads(d)
    draw_today(d)
    draw_world(d)
    draw_stories(d)
    draw_bottom(d)
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    img.save(TARGET, optimize=True)
    size = os.path.getsize(TARGET)
    print("wrote %s (%dx%d, %d bytes)" % (TARGET, W, H, size))
    assert size <= 1048576, "entry.png over the 1 MiB limit"


if __name__ == "__main__":
    main()
