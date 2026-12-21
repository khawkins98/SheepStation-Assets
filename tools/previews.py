"""Render original app illustrations as big-endian RGB555 Discover previews."""

import hashlib
import json

from draw import ROOT, channels, colors, icon

# Each drawing illustrates the app's purpose without reproducing a guest window.
# The same original Finder icon identifies the app in its illustration.
SCENES = {
    'CueSheet': ('Desk', 'amber', (
        'r...m.b....', 'r...m.b..b.', 'rr..mbb..b.', 'rrrrmbb.bbb',
        'rr..mbb..b.', 'r...m.b..b.', 'r...m.b....',
    )),
    'PressCheck': ('PressCheck', 'rose', (
        '.........', 'rrrrr...g', 'r...r..g.', 'rrrrr.g..',
        'r...rg...', 'rrrrr....', '.........',
    )),
    'PressView': ('PressView', 'blue', (
        '..mmmm...', '..m..mm..', '..m...m..', 'bbbbb.m..',
        '.bb.bbm..', 'bbbbb.m..', '..mmmmm..',
    )),
    'Scout': ('Scout', 'sage', (
        '..ggg....', '.g...g...', 'g..b..g..', 'g..b..g..',
        '.g...g...', '..gggmb..', '.......bb',
    )),
    'ScriptDeck': ('ScriptDeck', 'amber', (
        '.....m...', 'rrr..m.bb', 'r....m.b.', 'rrr..m.bb',
        '..r..m.b.', 'rrr..m.bb', '.....m...',
    )),
    'SheepArchive': ('SheepArchive', 'rose', (
        'rrrrrrrrr', 'rgggrgggr', 'rgggrgggr', 'rgggggggr',
        'rgggmgggr', 'rgggmgggr', 'rrrrrrrrr',
    )),
    'SheepCommander': ('SheepCommander', 'blue', (
        'bb..m..gg', 'bb..m..gg', '....m....', '..rrrrr..',
        '..r...r..', 'bb..m..gg', 'bb..m..gg',
    )),
    'SheepDisk': ('SheepDisk', 'sage', (
        'bbbb..rrr', 'bbbb..rrr', 'bbbb..rrr', 'bbbb.....',
        'bbbb..ggg', '......ggg', 'mmmm..ggg',
    )),
    'SheepEdit': ('SheepEdit', 'rose', (
        'mmmm....r', '.......rr', 'mmm...rr.', '.....rr..',
        'mm..rr...', '...br....', '...b.....',
    )),
    'SheepFetch': ('SheepFetch', 'blue', (
        '...bbb...', '...bbb...', 'b..bbb..b', '.b.bbb.b.',
        '..bbbbb..', 'g...b...g', 'ggggggggg',
    )),
    'SheepMonitor': ('Monitor', 'sage', (
        '.........', '....g....', '....g....', 'gg.gg...g',
        '..gg.g.g.', '.....gg..', '.........',
    )),
    'SheepShell': ('SheepShell', 'blue', (
        '.........', '.b.......', '..b......', '...b.....',
        '..b......', '.b...ggg.', '.........',
    )),
    'TimeCapsule': ('TimeCapsule', 'amber', (
        '..rrrrr..', '.r..b..r.', 'r...b...r', 'r...bbb.r',
        '..g.....r', '.ggg...r.', '...rrrr..',
    )),
    'WaveDeck': ('WaveDeck', 'sage', (
        '...g.....', '..gg.....', '.ggg.....', 'gggg.m.bb',
        '.ggg.m.b.', '..gg.m.bb', '...g.....',
    )),
}

BACKDROPS = {
    'amber': (242, 219, 180),
    'rose': (239, 209, 195),
    'blue': (203, 222, 230),
    'sage': (213, 227, 207),
}
INK = {
    'b': (93, 177, 229),
    'g': (171, 218, 146),
    'm': (112, 132, 156),
    'r': (247, 185, 116),
}


def rgb555(rgb):
    red, green, blue = (component >> 3 for component in rgb)
    return ((red << 10) | (green << 5) | blue).to_bytes(2, 'big')


def render(kind, backdrop, motif):
    # Draw on a 90-by-54 grid and scale by an integer to keep the pixel art sharp.
    scale = 4
    pixels = [[rgb555(BACKDROPS[backdrop])] * 90 for _ in range(54)]

    def box(x, y, width, height, rgb):
        color = rgb555(rgb)
        for row in pixels[y:y + height]:
            row[x:x + width] = [color] * width

    box(6, 8, 78, 41, (133, 142, 138))
    box(5, 6, 78, 41, (250, 244, 224))
    box(43, 9, 37, 35, (40, 51, 65))
    box(44, 10, 35, 33, (34, 45, 59))

    for y, row in enumerate(icon(kind, 32), start=10):
        for x, color in enumerate(row, start=8):
            if color != '.':
                pixels[y][x] = rgb555(channels(colors[color][0]))

    for y, row in enumerate(motif):
        start = 43 + (37 - len(row) * 3) // 2
        for x, cell in enumerate(row):
            if cell in INK:
                box(start + x * 3, 14 + y * 4, 3, 3, INK[cell])

    return b''.join(
        b''.join(pixel * scale for pixel in row) * scale for row in pixels
    )


def main():
    manifest_path = ROOT / 'previews/resources.json'
    manifest = json.loads(manifest_path.read_bytes())
    files = {}
    for name, (kind, backdrop, motif) in SCENES.items():
        data = render(kind, backdrop, motif)
        path = f'previews/{name}.s16'
        (ROOT / path).write_bytes(data)
        files[path] = hashlib.sha256(data).hexdigest()
    manifest['illustrations'] = {
        'source': 'Original catalog illustrations rendered by tools/previews.py from procedural icons and purpose drawings.',
        'license': 'CC-BY-4.0',
        'files': files,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
