"""Make the assets that are embedded in the summary page and the dashboard. Run by hand, not in CI.

Mark's office PC showed every .webp image and .woff2 font as missing, so both pages carry their images
(JPG/PNG) and font inside the HTML. This script prepares those files once; the page builds only read them.

    python tracker/designs/concordance/make_embeds.py path/to/NunitoSans[YTLC,opsz,wdth,wght].ttf [path/to/robots-usc-original.jpg]

Mark asked for Avenir Next (2026-12-29). It is a commercial font, so the pages use it where the device has it
(Apple) and embed Nunito Sans, a similar free font, for everyone else.
Font source: github.com/google/fonts, ofl/nunitosans (SIL Open Font License 1.1; see fonts/NunitoSans-OFL.txt).
The robot original (2000x1150) is not in the repo; the download command is in docs/meetings.md, 2026-12-25.
Without it, the existing robots.jpg is kept.
Needs Pillow, fonttools and brotli.
"""
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ASSETS, FONTS = HERE / "assets", HERE / "fonts"


def flat_jpg(src, dst, width, quality=84):
    im = Image.open(ASSETS / src).convert("RGBA")
    page = Image.new("RGBA", im.size, "white")
    page.alpha_composite(im)
    im = page.convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(ASSETS / dst, quality=quality, optimize=True, progressive=True)


def robots_jpg(src):
    """The whole row, front robot included; near-white floor lifted to the page's white."""
    im = Image.open(src).convert("RGB").crop((0, 125, 1790, 1145)).resize((1062, 605), Image.LANCZOS)
    im = im.point(lambda v: 255 if v >= 250 else v)
    im.save(ASSETS / "robots.jpg", quality=82, optimize=True, progressive=True)


def small_png(src, dst, width):
    im = Image.open(ASSETS / src).convert("RGBA")
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.quantize(128, method=Image.Quantize.FASTOCTREE).save(ASSETS / dst, optimize=True)


def font(src):
    f = TTFont(src)
    opt = subset.Options()
    opt.layout_features = ["kern", "liga", "calt", "ccmp", "locl", "mark", "mkmk", "tnum", "lnum"]
    opt.flavor = "woff2"
    s = subset.Subsetter(opt)
    s.populate(unicodes=[*range(0x20, 0x7F), *range(0xA0, 0x180), 0x2010, 0x2011, 0x2013, 0x2014, 0x2018, 0x2019,
                         0x201C, 0x201D, 0x2022, 0x2026, 0x2190, 0x2191, 0x2192, 0x2193, 0x2212, 0x2264, 0x2265])
    s.subset(f)
    f = instancer.instantiateVariableFont(f, {"wdth": 100, "opsz": 12, "YTLC": 500, "wght": (400, 700)})
    subset.save_font(f, str(FONTS / "nunitosans.woff2"), opt)


def share_card(src):
    card = Image.new("RGB", (1200, 630), "white")
    robots = Image.open(ASSETS / "robots.jpg")
    card.paste(robots.resize((620, round(robots.height * 620 / robots.width)), Image.LANCZOS), (290, 255))
    draw = ImageDraw.Draw(card)

    def line(text, y, size, weight, fill="#111111"):
        f = ImageFont.truetype(src, size)
        f.set_variation_by_axes([weight, 100, 12, 500])
        draw.text((600, y), text, font=f, fill=fill, anchor="ma")

    line("The Convergence Monitor", 42, 78, 700)
    line("The world's first real-time tracker of the", 146, 32, 400)
    line("AI-driven homogenization of human expression", 188, 32, 400, "#d93025")
    card.save(ASSETS / "share-robots.jpg", quality=88, optimize=True, progressive=True)


if __name__ == "__main__":
    if len(sys.argv) > 2:
        robots_jpg(sys.argv[2])
    flat_jpg("robot-scene.webp", "robot-scene.jpg", 1400, 76)
    small_png("robot-unit.webp", "robot-unit.png", 144)
    font(sys.argv[1])
    share_card(sys.argv[1])
    for p in (ASSETS / "robots.jpg", ASSETS / "robot-scene.jpg", ASSETS / "robot-unit.png", FONTS / "nunitosans.woff2"):
        print(p.name, p.stat().st_size)
