import os
import textwrap
import matplotlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 2300
FONT_DIR = os.path.join(os.path.dirname(matplotlib.__file__), "mpl-data", "fonts", "ttf")

def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

def gradient(w, h, top, bottom):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        t = y / (h - 1)
        row = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        for x in range(w):
            px[x, y] = row
    return img

def wrap_lines(text, width, max_lines):
    lines = textwrap.wrap(text, width=width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(".,; ") + "..."
    return "\n".join(lines)

def draw_image(summary, date_str, path):
    img = gradient(W, H, (10, 14, 32), (24, 18, 58))

    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-200, -300, W + 200, 380], fill=(79, 70, 229))
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img = Image.blend(img, Image.composite(glow, img, glow.convert("L")), 0.55)

    d = ImageDraw.Draw(img)
    d.text((70, 70), "WORLD NEWS", font=font(34, True), fill="#a5b4fc")
    d.text((70, 125), summary["title"], font=font(80, True), fill="#ffffff")
    d.text((70, 235), date_str, font=font(40), fill="#c7d2fe")

    colors = ["#38bdf8", "#f472b6", "#facc15", "#4ade80", "#fb923c"]
    card_h = 380
    y = 340
    for i, story in enumerate(summary["stories"][:5]):
        c = colors[i % len(colors)]
        d.rounded_rectangle([60, y, W - 60, y + card_h], radius=32, fill="#1b2142", outline="#2e3669", width=2)
        d.rounded_rectangle([60, y, 78, y + card_h], radius=9, fill=c)
        d.text((115, y + 25), "0" + str(i + 1), font=font(34, True), fill=c)
        head = wrap_lines(story["headline"], 28, 2)
        d.multiline_text((115, y + 75), head, font=font(46, True), fill="#ffffff", spacing=8)
        detail = wrap_lines(story["detail"], 44, 3)
        d.multiline_text((115, y + 215), detail, font=font(32), fill="#b6bfe0", spacing=8)
        y += card_h + 30

    d.text((70, H - 80), "Summed up in one image", font=font(30), fill="#6b74a8")
    img.save(path)
