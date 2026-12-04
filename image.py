import os
import textwrap
import matplotlib
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 1600

FONT_DIR = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

def draw_image(summary, date_str, path):
    img = Image.new("RGB", (W, H), "#0f172a")
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 220], fill="#1e293b")
    d.text((60, 50), summary["title"], font=font(64, True), fill="#f8fafc")
    d.text((60, 140), date_str, font=font(34), fill="#94a3b8")

    colors = ["#38bdf8", "#f472b6", "#facc15", "#4ade80", "#fb923c"]
    y = 270
    for i, story in enumerate(summary["stories"][:5]):
        c = colors[i % len(colors)]
        d.rectangle([60, y, 76, y + 200], fill=c)
        d.text((110, y), story["headline"], font=font(44, True), fill="#f8fafc")
        wrapped = textwrap.fill(story["detail"], width=48)
        d.multiline_text((110, y + 80), wrapped, font=font(32), fill="#cbd5e1", spacing=8)
        y += 260

    img.save(path)
