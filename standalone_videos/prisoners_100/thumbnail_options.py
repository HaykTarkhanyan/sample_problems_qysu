"""Three alternative thumbnails for V1 plus one review page with all four and the title ideas (owner, 2026-12-12:
"open thoubail so i can view and have 3 other alternatives also pls suggest more titles"). The owner picked T4
(thumbnails/t4_your_number.jpg, live on YouTube) and title N3. Run from the repo root: python
standalone_videos/prisoners_100/thumbnail_options.py (about 5 s; needs the 1080p30 render in animations/media)."""
import base64
import io
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "standalone_videos"))
import make_thumbnail as mt  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
VIDEO = REPO / "animations/media/videos/prisoners_narrated/1080p30/PrisonersNarrated.mp4"
OUT = REPO / "standalone_videos/prisoners_100/thumbnails"
OUT.mkdir(exist_ok=True)
W, H, LEFT = mt.W, mt.H, mt.LEFT


def base(t, crop, pic_x=mt.PIC_X, fade=mt.FADE, warm=mt.ORANGE):
    """Background lights and the faded picture on the right, as in make_thumbnail.main()."""
    frame = mt.grab(VIDEO, t)
    pic = frame.crop(crop)
    pw, ph = W - pic_x, H
    s = max(pw / pic.width, ph / pic.height)
    pic = pic.resize((round(pic.width * s), round(pic.height * s)), Image.LANCZOS)
    l, tp = (pic.width - pw) // 2, (pic.height - ph) // 2
    pic = pic.crop((l, tp, l + pw, tp + ph))
    img = Image.new("RGBA", (W, H), mt.BG + (255,))
    light = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(light)
    d.ellipse((-120, 170, 560, 650), fill=warm + (40,))
    d.ellipse((700, -100, 1400, 600), fill=mt.BLUE + (28,))
    img.alpha_composite(light.filter(ImageFilter.GaussianBlur(110)))
    mask = Image.new("L", (pw, ph), 255)
    md = ImageDraw.Draw(mask)
    for x in range(fade):
        md.line([(x, 0), (x, ph)], fill=round(255 * (x / fade) ** 1.6))
    img.paste(pic.convert("RGBA"), (pic_x, 0), mask)
    return img


def badge(img, center, text, r=92, fill=mt.ORANGE, ink=mt.BG):
    """A round sticker with a number, slightly tilted."""
    layer = Image.new("RGBA", (2 * r + 40, 2 * r + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse((20, 20, 20 + 2 * r, 20 + 2 * r), fill=fill + (255,), outline=(255, 255, 255, 255), width=6)
    f = mt.fit_size(d, text, "Mardoto-Black.ttf", 88, 2 * r - 30)
    tw = d.textlength(text, font=f)
    d.text((20 + r - tw / 2, 20 + r - f.size * 0.62), text, font=f, fill=ink + (255,))
    layer = layer.rotate(8, resample=Image.BICUBIC)
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((center[0] - r, center[1] - r, center[0] + r, center[1] + r), fill=fill + (150,))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(30)))
    img.alpha_composite(layer, (center[0] - r - 20, center[1] - r - 20))


def save(img, name):
    p = OUT / name
    img.convert("RGB").save(p, quality=93)
    print(p.name, p.stat().st_size // 1024, "KB")
    return p


# T2 stakes: all or nobody, over the red 'nobody' block
img = base(22.5, (1180, 235, 1820, 990), pic_x=640, fade=150, warm=mt.RED)
d = ImageDraw.Draw(img)
fk = mt.fit_size(d, "100 բանտարկյալ", "Mardoto-Black.ttf", 60, 560)
mt.glow_text(img, (LEFT, 50), "100 բանտարկյալ", fk, mt.INK, (0, 0, 0), 8)
f1 = mt.fit_size(d, "Բոլորը", "Mardoto-Black.ttf", 190, 560)
mt.glow_text(img, (LEFT - 4, 150), "Բոլորը", f1, mt.BLUE, mt.BLUE, 20)
f2 = mt.fit_size(d, "կամ ոչ ոք", "Mardoto-Black.ttf", 150, 600)
mt.glow_text(img, (LEFT, 150 + f1.size + 10), "կամ ոչ ոք", f2, mt.RED, mt.RED, 18)
badge(img, (470, 600), "31%")
t2 = save(img, "t2_all_or_nobody.jpg")

# T3 the million: never below 30%, over the 1/x bars
img = base(652, (0, 380, 1010, 1010), pic_x=700, fade=170)
d = ImageDraw.Draw(img)
fk = mt.fit_size(d, "1 000 000 բանտարկյալ", "Mardoto-Black.ttf", 60, 600)
mt.glow_text(img, (LEFT, 50), "1 000 000 բանտարկյալ", fk, mt.INK, (0, 0, 0), 8)
fbig = mt.fit_size(d, "> 30%", "Mardoto-Black.ttf", 260, 600)
mt.glow_text(img, (LEFT - 8, 150), "> 30%", fbig, mt.ORANGE, mt.ORANGE, 26)
fq = mt.fit_size(d, "Ինչո՞ւ", "Mardoto-Black.ttf", 110, 560)
mt.glow_text(img, (LEFT, H - fq.size - 70), "Ինչո՞ւ", fq, mt.BLUE, mt.BLUE, 14)
t3 = save(img, "t3_million.jpg")

# T4 the viewer's question, over the room of 100 boxes with prisoner 1 and his '?'
img = base(14, (330, 150, 1110, 1000), pic_x=600, fade=150)
d = ImageDraw.Draw(img)
fk = mt.fit_size(d, "100 արկղ, 50 փորձ", "Mardoto-Bold.ttf", 54, 560)
mt.glow_text(img, (LEFT, 54), "100 արկղ, 50 փորձ", fk, mt.INK, (0, 0, 0), 8)
f1 = mt.fit_size(d, "Կգտնե՞ք", "Mardoto-Black.ttf", 170, 580)
mt.glow_text(img, (LEFT - 4, 150), "Կգտնե՞ք", f1, mt.INK, (0, 0, 0), 10)
f2 = mt.fit_size(d, "Ձեր համարը", "Mardoto-Black.ttf", 120, 560)
mt.glow_text(img, (LEFT, 150 + f1.size + 6), "Ձեր համարը", f2, mt.ORANGE, mt.ORANGE, 16)
badge(img, (470, 605), "31%", fill=mt.BLUE, ink=(255, 255, 255))
t4 = save(img, "t4_your_number.jpg")

t1 = REPO / "standalone_videos/prisoners_100/thumbnails/t1_paradox.jpg"
OPTIONS = [
    ("T1", t1, "Current (on YouTube now): the paradox", "Guessing ~0% struck out, a huge 31%, 'How?', the loops on the right."),
    ("T2", t2, "The stakes: all or nobody", "'All' in blue, 'or nobody' in red over the red block of prisoners; the 31% as a sticker."),
    ("T3", t3, "The million", "Even with 1,000,000 prisoners the chance stays above 30%: the second surprise of the video."),
    ("T4", t4, "The viewer's question", "'Will you find your number?' over the room of 100 boxes and prisoner 1 with his '?'."),
]
TITLES = [
    ("N1", "Հարյուր բանտարկյալների խնդիրը. ինչպե՞ս փրկել բոլորին 31% հավանականությամբ", "current; the name for search, then the hook"),
    ("N2", "100 բանտարկյալ, 100 արկղ. գուշակելով՝ գրեթե 0%, այս պլանով՝ 31%", "the contrast, with numbers (numbers draw clicks)"),
    ("N3", "Գրեթե անհնարինից՝ 31%. հարյուր բանտարկյալների խնդիրը", "short; the jump from impossible"),
    ("N4", "Բոլորը կամ ոչ ոք. հարյուր բանտարկյալների խնդիրը", "goes with T2"),
    ("N5", "Կգտնե՞ք Ձեր համարը. հարյուր բանտարկյալների խնդիրը", "goes with T4; speaks to the viewer"),
    ("N6", "Մեկ միլիոն բանտարկյալ, և դեռ 30%. հարյուր բանտարկյալների խնդիրը", "goes with T3; the second surprise"),
    ("N7", "Մաթեմատիկական հնարք, որը փրկում է հարյուր բանտարկյալի", "no numbers; a story title"),
    ("N8", "Հարյուր բանտարկյալ, մեկ պլան և 31% շանս", "short and rhythmic"),
]


def b64(p):
    return base64.b64encode(Path(p).read_bytes()).decode()


secs = []
for oid, p, name, why in OPTIONS:
    secs.append(f"""<section id="{oid}"><details open><summary><b>{oid}</b> {name}</summary>
<p class="why">{why}</p><img src="data:image/jpeg;base64,{b64(p)}" alt="{oid}">
<p class="small">Small, as in YouTube's suggestions:</p><img class="tiny" src="data:image/jpeg;base64,{b64(p)}" alt="{oid} small"></details></section>""")
rows = "".join(f"<tr><td><b>{i}</b></td><td class='hy'>{t}</td><td class='n'>{len(t)}</td><td>{why}</td></tr>" for i, t, why in TITLES)
toc = "".join(f'<li><a href="#{o[0]}">{o[0]} {o[2]}</a></li>' for o in OPTIONS)
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>V1 thumbnails and titles</title><style>
body {{ margin: 0; font: 15px/1.5 system-ui, "Segoe UI", sans-serif; color: #1d1d1f; background: #f5f5f7; }}
nav {{ position: fixed; top: 0; left: 0; width: 230px; height: 100vh; overflow: auto; padding: 18px 14px; background: #fff; border-right: 1px solid #e2e2e5; box-sizing: border-box; }}
nav ul {{ list-style: none; padding: 0; margin: 0; }} nav li {{ margin: 6px 0; }} nav a {{ color: #0033A0; text-decoration: none; }}
main {{ margin-left: 250px; padding: 18px 26px 60px; max-width: 1340px; }}
details {{ background: #fff; border: 1px solid #e2e2e5; border-radius: 10px; padding: 10px 16px; margin: 0 0 18px; }}
summary {{ cursor: pointer; font-size: 17px; }} img {{ width: 100%; max-width: 1280px; border-radius: 8px; display: block; }}
img.tiny {{ width: 246px; border-radius: 6px; }} .why {{ color: #3c4043; }} .small {{ color: #6b6f76; font-size: 13px; margin: 10px 0 4px; }}
table {{ border-collapse: collapse; width: 100%; table-layout: fixed; background: #fff; }}
th, td {{ border-bottom: 1px solid #e2e2e5; padding: 7px 8px; text-align: left; vertical-align: top; }}
td.hy {{ font-size: 16px; }} td.n, th.n {{ text-align: right; }}
@media (max-width: 900px) {{ nav {{ position: static; width: auto; height: auto; }} main {{ margin-left: 0; }} }}
</style></head><body>
<nav><b>V1: 100 prisoners</b><ul><li><a href="#thumbs">Thumbnails</a><ul style="padding-left:12px">{toc}</ul></li><li><a href="#titles">Titles</a></li></ul></nav>
<main><h1>Thumbnails and titles for the 100 prisoners video</h1>
<p>T1 is on YouTube now (<a href="https://youtu.be/XEu--R7hrDo">youtu.be/XEu--R7hrDo</a>, Unlisted). Select text and press C to leave a comment; say which thumbnail and title you want and I will switch them.</p>
<h2 id="thumbs">Thumbnails</h2>{''.join(secs)}
<section id="titles"><details open><summary><b>Titles</b> (N1 is the current one)</summary>
<p class="why">YouTube shows about 60-70 characters in search before cutting a title.</p>
<table><colgroup><col style="width:48px"><col><col style="width:60px"><col style="width:30%"></colgroup>
<thead><tr><th>ID</th><th>Title</th><th class="n">Chars</th><th>Why</th></tr></thead><tbody>{rows}</tbody></table></details></section>
</main></body></html>"""
page = REPO / "standalone_videos/prisoners_100/thumbnail_options.html"
page.write_text(html, encoding="utf-8")
(OUT / "titles.txt").write_text("\n".join(f"{i}\t{t}" for i, t, _ in TITLES) + "\n", encoding="utf-8")
print(page, page.stat().st_size // 1024, "KB")
