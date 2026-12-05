#!/usr/bin/env python3
# Builds the Cat Ear Turtles front textures from CC: Tweaked's originals: removes the drive slot and draws
# dot eyes and a ":3" mouth. Needs Pillow.
#   python3 scripts/make-turtle-faces.py <CC: Tweaked assets/computercraft/textures/block> \
#     modpack/resourcepacks/cat-ear-turtles/assets/computercraft/textures/block
# The front face uses texels (0,0)-(24,24) of each 32x32 image; the panel is x 2..21, y 2..21.
import sys
from PIL import Image

SRC, DST = sys.argv[1:3]
DARK = (0x2e, 0x2e, 0x2e, 255)
CLEAR = (0, 0, 0, 0)
SLOT_ROWS, SLOT_COLS = (5, 6), range(4, 20)  # the original drive slot
# Pixel art, top-left origin; 'D' is dark, '.' leaves the texture alone
ART = [
    ((6, 4), ['DD', 'DD', 'DD']),                          # left eye
    ((16, 4), ['DD', 'DD', 'DD']),                         # right eye
    ((8, 15), ['D......D', '.D.DD.D.', '..D..D..']),       # :3 mouth
]

def face():
    for (ox, oy), rows in ART:
        for dy, row in enumerate(rows):
            for dx, ch in enumerate(row):
                if ch == 'D':
                    yield ox + dx, oy + dy

def remove_slot(p, clear=None):
    top, bottom = SLOT_ROWS
    for x in SLOT_COLS:
        if clear is None:  # patch with the rows just above and below
            p[x, top], p[x, bottom] = p[x, top - 1], p[x, bottom + 1]
        else:
            p[x, top] = p[x, bottom] = clear

# Normal and advanced turtles: one opaque texture each
for name in ['turtle_normal_front', 'turtle_advanced_front']:
    im = Image.open(f'{SRC}/{name}.png').convert('RGBA'); p = im.load()
    remove_slot(p)
    for x, y in face(): p[x, y] = DARK
    im.save(f'{DST}/{name}.png')

# Dyed turtles: a tinted body layer over an untinted frame layer; cut the face out of the body, draw it on the frame
body = Image.open(f'{SRC}/turtle_colour_body_front.png').convert('RGBA'); b = body.load()
frame = Image.open(f'{SRC}/turtle_colour_frame_front.png').convert('RGBA'); f = frame.load()
remove_slot(b); remove_slot(f, CLEAR)
for x, y in face(): b[x, y] = CLEAR; f[x, y] = DARK
body.save(f'{DST}/turtle_colour_body_front.png'); frame.save(f'{DST}/turtle_colour_frame_front.png')
