"""Render the reliable animated profile banner on macOS. Requires Pillow.

Run render_assets.py first. The GIF is committed so GitHub needs no render step.
"""
import os
from pathlib import Path
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets/readme'
FONT = '/System/Library/Fonts/Menlo.ttc'
PHRASES = (
    'building ideas into working products',
    'exploring the whole stack',
    'turning ideas into useful tools',
)


def main():
    with tempfile.TemporaryDirectory() as temp:
        png = Path(temp) / 'banner-base.png'
        env = os.environ.copy()
        env['CLANG_MODULE_CACHE_PATH'] = str(Path(temp) / 'clang-cache')
        subprocess.run(['swift', str(ROOT / 'scripts/svg_to_png.swift'),
                        str(ASSETS / 'header-base.svg'), str(png)],
                       check=True, env=env)
        base = Image.open(png).convert('RGB')

    font = ImageFont.truetype(FONT, 25)
    palette = base.quantize(colors=220, method=Image.Quantize.MEDIANCUT)
    colors = palette.getpalette()
    for index, rgb in enumerate(((77, 227, 154), (255, 95, 87),
                                 (254, 188, 46), (40, 200, 64),
                                 (227, 235, 234), (133, 212, 210)), start=220):
        colors[index * 3:index * 3 + 3] = rgb
    palette.putpalette(colors)

    frames = []
    for phrase in PHRASES:
        for tick in range(48):  # Four seconds per line at 12 frames per second.
            if tick < 25:
                count = min(len(phrase), round((tick + 1) * len(phrase) / 25))
            elif tick < 40:
                count = len(phrase)
            elif tick < 46:
                count = max(1, round((46 - tick) * len(phrase) / 6))
            else:
                count = 1
            visible = phrase[:count]
            frame = base.copy()
            draw = ImageDraw.Draw(frame)
            draw.text((134, 358), '$', font=font, anchor='ls', fill='#4de39a')
            draw.text((166, 358), visible, font=font, anchor='ls', fill='#e3ebea')
            if tick < 25 or tick % 8 < 6:
                x = round(166 + font.getlength(visible) + 4)
                draw.rounded_rectangle((x, 337, x + 8, 363), radius=2, fill='#4de39a')
            frames.append(frame.quantize(palette=palette, dither=Image.Dither.NONE))

    frames[0].save(ASSETS / 'header@2x.gif', save_all=True,
                   append_images=frames[1:], duration=83, loop=0,
                   disposal=1, optimize=True)


if __name__ == '__main__':
    main()
