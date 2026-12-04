from PIL import Image, ImageDraw, ImageFont
import textwrap

W, H = 1200, 1600

FONT_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-{r}.ttf",
]

def font(size, bold=False):
    for p in FONT_PATHS:
        path = p.format(b="-Bold" if bold else "", r="Bold" if bold else "Regular")
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()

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
