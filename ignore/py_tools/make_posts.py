"""Three SVG pictures, each showing a set of three Riverbend posts at one rubric level.
Posts are drawn at 1/4 size: square 270x270, portrait 270x338, Story 270x480."""
from pathlib import Path

OUT = Path("C:/Users/gmccarthy/Documents/PC_RTD_GITHUB_resources/PC-MultiMedia/docs/graphic_design/images/examples")
OUT.mkdir(parents=True, exist_ok=True)

GREEN, YELLOW, BROWN, CREAM = "#2E7D32", "#F9C80E", "#5D4037", "#FFF8E7"
ROUND = "'Arial Rounded MT Bold','Nunito',Arial,sans-serif"
PLAIN = "Arial,Helvetica,sans-serif"

POSTS = [(0, 270, 270, "Square"), (300, 270, 338, "Portrait"), (600, 270, 480, "Story")]


def svg(title, desc, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 530" role="img" aria-labelledby="t d">
<title id="t">{title}</title>
<desc id="d">{desc}</desc>
<rect width="880" height="530" fill="#eef1f4"/>
{body}
{''.join(f'<text x="{x + 5 + w / 2}" y="522" text-anchor="middle" font-family="{PLAIN}" font-size="13" fill="#555">{lbl}</text>' for x, w, h, lbl in POSTS)}
</svg>
'''


def frame(x, w, h, inner, bg):
    """A post at (x+5, 10) with a thin border, clipped to its size."""
    cid = f"c{x}"
    return (f'<clipPath id="{cid}"><rect x="{x + 5}" y="10" width="{w}" height="{h}"/></clipPath>'
            f'<g clip-path="url(#{cid})"><rect x="{x + 5}" y="10" width="{w}" height="{h}" fill="{bg}"/>{inner}</g>'
            f'<rect x="{x + 5}" y="10" width="{w}" height="{h}" fill="none" stroke="#c7cdd3"/>')


def plants(x, y, w, h, dark=False):
    """A simple 'photo' of a garden bed: sky, soil and seedlings."""
    sky = "#9fd3f0" if not dark else "#7fb7d6"
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sky}"/>',
           f'<rect x="{x}" y="{y + h * 0.62}" width="{w}" height="{h * 0.38}" fill="{BROWN}"/>']
    n = 6
    for i in range(n):
        px = x + w * (i + 0.5) / n
        py = y + h * 0.64
        out.append(f'<path d="M{px},{py} q-10,-{h*0.2} 0,-{h*0.3} q10,{h*0.1} 0,{h*0.3}" fill="#43a047"/>')
        out.append(f'<path d="M{px},{py - h*0.12} q-{w*0.06},-{h*0.08} -{w*0.08},-{h*0.02}" stroke="#2e7d32" stroke-width="3" fill="none"/>')
    return "".join(out)


def logo(cx, cy, r=14, sx=1.0, sy=1.0):
    return (f'<g transform="translate({cx},{cy}) scale({sx},{sy})">'
            f'<circle r="{r}" fill="{GREEN}"/><path d="M0,{r*0.6} q-{r*0.7},-{r*0.5} 0,-{r*1.2} q{r*0.7},{r*0.7} 0,{r*1.2}" fill="{YELLOW}"/></g>')


def t(x, y, s, size, fill, family=PLAIN, weight="normal", anchor="middle", extra=""):
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{s}</text>'


# ------------------------------------------------------------------ Developing
b = []
x, w, h, _ = POSTS[0]
b.append(frame(x, w, h, plants(x + 5, 10, w, h) +
               t(x + 12, 40, "Volunteer at Riverbend Community Garden!", 15, "#ffffff", "'Times New Roman',serif", anchor="start") +
               t(x + 12, 60, "It is really fun and you meet people and learn about plants", 10, "#ffffff", PLAIN, anchor="start") +
               logo(x + 250, 260, 12, 1.6, 0.8), "#ffffff"))
x, w, h, _ = POSTS[1]
b.append(frame(x, w, h,
               t(x + 140, 60, "Volunteer days", 30, "#e91e63", "'Comic Sans MS',cursive") +
               t(x + 140, 150, "Saturdays 9 am to 12 pm", 14, YELLOW) +
               t(x + 140, 172, "Sign up at riverbend.example.org", 14, YELLOW) +
               t(x + 140, 194, "Ages 12 to 18", 14, YELLOW) +
               logo(x + 30, 330, 12), "#fff0f5"))
x, w, h, _ = POSTS[2]
b.append(frame(x, w, h,
               t(x + 140, 120, "THIS SATURDAY", 24, "#ffffff", "Impact,sans-serif") +
               t(x + 140, 250, "come and help plant seeds", 12, "#cccccc") +
               t(x + 140, 470, "Riverbend", 12, "#ffffff"), "#212121"))
(OUT / "posts_developing.svg").write_text(svg(
    "Developing example: three Riverbend posts",
    "Three posts that do not look like a set. The square post has small white text over a busy photo, "
    "a different font and a stretched logo. The portrait post is pink with a comic font and pale yellow "
    "details that are hard to read. The Story is black with a third font and grey text.",
    "\n".join(b)), encoding="utf-8")

# ------------------------------------------------------------------ Proficient
def heading(x, y, s, size=28):
    return t(x, y, s, size, GREEN, ROUND, "bold")


b = []
x, w, h, _ = POSTS[0]
b.append(frame(x, w, h,
               f'<rect x="{x + 5}" y="10" width="{w}" height="150" fill="none"/>' +
               plants(x + 25, 25, 230, 140) +
               heading(x + 140, 200, "Grow with us") +
               t(x + 140, 224, "Make friends. Learn new skills.", 13, BROWN) +
               logo(x + 140, 255, 11), CREAM))
x, w, h, _ = POSTS[1]
b.append(frame(x, w, h,
               heading(x + 140, 60, "Volunteer days") +
               f'<rect x="{x + 35}" y="85" width="210" height="4" fill="{YELLOW}"/>' +
               t(x + 140, 130, "Every Saturday", 18, BROWN, PLAIN, "bold") +
               t(x + 140, 155, "9 am to 12 pm", 16, BROWN) +
               t(x + 140, 195, "Ages 12 to 18", 16, BROWN) +
               t(x + 140, 235, "Sign up at riverbend.example.org", 13, BROWN) +
               logo(x + 140, 312, 11), CREAM))
x, w, h, _ = POSTS[2]
b.append(frame(x, w, h,
               plants(x + 25, 70, 230, 150) +
               heading(x + 140, 270, "This Saturday", 30) +
               t(x + 140, 300, "9 am to 12 pm", 16, BROWN) +
               t(x + 140, 330, "Come and help us plant", 14, BROWN) +
               logo(x + 140, 410, 12), CREAM))
(OUT / "posts_proficient.svg").write_text(svg(
    "Proficient example: three Riverbend posts",
    "Three posts that clearly belong together. Each has a cream background, a bold green rounded heading, "
    "brown details and the logo centred at the bottom. The square and Story posts use the same edited garden photo.",
    "\n".join(b)), encoding="utf-8")

# ------------------------------------------------------------------ Advanced
def leaf(x, y, s=1.0, rot=0, fill=YELLOW):
    return f'<path transform="translate({x},{y}) rotate({rot}) scale({s})" d="M0,0 q12,-18 28,0 q-14,18 -28,0z" fill="{fill}"/>'


def photo_mask(x, y, w, h, uid):
    """The garden photo inside a rounded 'arch' mask, like a layer mask."""
    return (f'<clipPath id="m{uid}"><path d="M{x},{y + h} V{y + w / 2} a{w / 2},{w / 2} 0 0 1 {w},0 V{y + h}z"/></clipPath>'
            f'<g clip-path="url(#m{uid})">{plants(x, y, w, h)}</g>')


def button(cx, cy, s):
    return (f'<rect x="{cx - 80}" y="{cy - 17}" width="160" height="34" rx="17" fill="{YELLOW}"/>' +
            t(cx, cy + 6, s, 15, BROWN, ROUND, "bold"))


b = []
x, w, h, _ = POSTS[0]
b.append(frame(x, w, h,
               f'<rect x="{x + 5}" y="10" width="{w}" height="14" fill="{GREEN}"/>' +
               photo_mask(x + 172, 45, 88, 205, "a") +
               t(x + 22, 88, "Grow", 36, GREEN, ROUND, "bold", "start") +
               t(x + 22, 128, "with us", 36, GREEN, ROUND, "bold", "start") +
               t(x + 22, 162, "Make friends.", 14, BROWN, anchor="start") +
               t(x + 22, 181, "Learn real skills.", 14, BROWN, anchor="start") +
               leaf(x + 24, 210, 0.8) + logo(x + 34, 250, 11), CREAM))
x, w, h, _ = POSTS[1]
b.append(frame(x, w, h,
               f'<rect x="{x + 5}" y="10" width="{w}" height="14" fill="{GREEN}"/>' +
               t(x + 22, 75, "Volunteer", 34, GREEN, ROUND, "bold", "start") +
               t(x + 22, 113, "days", 34, GREEN, ROUND, "bold", "start") +
               leaf(x + 205, 70, 1.2, -20) +
               t(x + 22, 160, "Every Saturday", 18, BROWN, PLAIN, "bold", "start") +
               t(x + 22, 184, "9 am to 12 pm", 16, BROWN, anchor="start") +
               t(x + 22, 214, "For ages 12 to 18", 16, BROWN, anchor="start") +
               t(x + 22, 238, "No experience needed", 16, BROWN, anchor="start") +
               button(x + 140, 285, "Sign up now") + logo(x + 34, 325, 10), CREAM))
x, w, h, _ = POSTS[2]
b.append(frame(x, w, h,
               f'<rect x="{x + 5}" y="10" width="{w}" height="14" fill="{GREEN}"/>' +
               photo_mask(x + 50, 80, 180, 140, "c") +
               t(x + 140, 262, "This", 36, GREEN, ROUND, "bold") +
               t(x + 140, 300, "Saturday", 36, GREEN, ROUND, "bold") +
               t(x + 140, 326, "9 am · bring a friend", 15, BROWN) +
               leaf(x + 40, 250, 0.7, 10) + leaf(x + 212, 250, 0.7, -10) +
               button(x + 140, 360, "Tap to sign up") + logo(x + 140, 394, 10) +
               f'<rect x="{x + 5}" y="10" width="{w}" height="62.5" fill="{GREEN}" opacity="0.08"/>' +
               f'<rect x="{x + 5}" y="{10 + h - 85}" width="{w}" height="85" fill="{GREEN}" opacity="0.08"/>' +
               t(x + 140, 52, "safe zone: keep clear", 10, "#5f7f62") +
               t(x + 140, 455, "safe zone: keep clear", 10, "#5f7f62"), CREAM))
(OUT / "posts_advanced.svg").write_text(svg(
    "Advanced example: three Riverbend posts",
    "A polished campaign. Every post has the same green bar at the top, big two-line rounded headings "
    "lined up on the left, a yellow leaf shape repeated as a motif, and a yellow call-to-action button. "
    "The garden photo sits inside an arch-shaped mask. Text stays clear of the top and bottom of the Story.",
    "\n".join(b)), encoding="utf-8")
print("done", [p.name for p in OUT.iterdir()])
