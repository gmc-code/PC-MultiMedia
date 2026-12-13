"""Make three example GIFs (Developing, Proficient, Advanced) for Brief A: Local hero."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path("C:/Users/gmccarthy/Documents/PC_RTD_GITHUB_resources/PC-MultiMedia/docs/animation/images/examples")
OUT.mkdir(parents=True, exist_ok=True)
S = 2            # draw at 2x, then shrink, for smooth edges
W = H = 400


def font(size, bold=True):
    for name in (["arialbd.ttf", "Arial Bold.ttf"] if bold else ["arial.ttf"]):
        try:
            return ImageFont.truetype(name, size * S)
        except OSError:
            pass
    return ImageFont.load_default()


def lerp(a, b, t):
    return a + (b - a) * t


def mix(c1, c2, t):
    return tuple(int(lerp(a, b, t)) for a, b in zip(c1, c2))


def ease(t):          # slow in and slow out
    return 0.5 - 0.5 * math.cos(math.pi * t)


def scene(day=1.0, wave_shift=0.0):
    """Sky, sea and sand. day=0 is night, day=1 is full day."""
    im = Image.new("RGB", (W * S, H * S))
    d = ImageDraw.Draw(im)
    top = mix((20, 30, 70), (120, 200, 240), day)
    bottom = mix((60, 60, 110), (250, 220, 170), day)
    for y in range(0, int(H * S * 0.55)):
        d.line([(0, y), (W * S, y)], fill=mix(top, bottom, y / (H * S * 0.55)))
    if day > 0.2:     # the sun rises
        sy = lerp(H * 0.5, H * 0.27, min(1, day)) * S
        d.ellipse([W * 0.80 * S, sy, W * 0.92 * S, sy + W * 0.12 * S], fill=(255, 210, 60))
    else:             # moon
        d.ellipse([W * 0.75 * S, 40 * S, W * 0.83 * S, 72 * S], fill=(240, 240, 220))
    sea = mix((20, 60, 110), (30, 130, 190), day)
    d.rectangle([0, H * 0.5 * S, W * S, H * 0.68 * S], fill=sea)
    # waves edge
    pts = []
    for x in range(0, W * S + 20, 10):
        pts.append((x, H * 0.68 * S + 6 * S * math.sin(x / (18 * S) + wave_shift)))
    d.polygon(pts + [(W * S, H * S), (0, H * S)], fill=mix((150, 130, 90), (240, 210, 150), day))
    d.line(pts, fill=(255, 255, 255), width=3 * S)
    return im, d


def turtle(d, x, y, scale=1.0, squash=1.0, flip=0.0, day=1.0):
    """A simple turtle seen from above, facing up (towards the sea)."""
    s = S * scale
    shell = mix((40, 80, 50), (60, 140, 70), day)
    skin = mix((70, 100, 70), (120, 180, 110), day)
    w, h = 26 * s / squash ** 0.5, 30 * s * squash
    for side in (-1, 1):                 # flippers
        fx = x * S + side * w * 0.9
        fy = y * S - h * 0.3 + flip * side * 5 * s
        d.ellipse([fx - 9 * s, fy - 5 * s, fx + 9 * s, fy + 5 * s], fill=skin)
        by = y * S + h * 0.55 - flip * side * 4 * s
        d.ellipse([x * S + side * w * 0.7 - 6 * s, by - 4 * s, x * S + side * w * 0.7 + 6 * s, by + 4 * s], fill=skin)
    d.ellipse([x * S - 7 * s, y * S - h - 10 * s, x * S + 7 * s, y * S - h + 4 * s], fill=skin)  # head
    d.ellipse([x * S - w, y * S - h, x * S + w, y * S + h], fill=shell)
    d.ellipse([x * S - w * 0.55, y * S - h * 0.55, x * S + w * 0.55, y * S + h * 0.55], outline=mix(shell, (0, 0, 0), 0.3), width=2 * S)


def text(d, words, y, size, fill, alpha=1.0, bg=None, shadow=True):
    f = font(size)
    box = d.textbbox((0, 0), words, font=f)
    tw = box[2] - box[0]
    x = (W * S - tw) / 2
    if shadow and alpha > 0:
        d.text((x + 2 * S, y * S + 2 * S), words, font=f, fill=mix(bg or (0, 0, 0), (0, 0, 0), 1))
    d.text((x, y * S), words, font=f, fill=fill)


def finish(frames):
    return [f.resize((W, H), Image.LANCZOS).convert("P", palette=Image.ADAPTIVE, colors=128) for f in frames]


def save(name, frames, delays):
    frames = finish(frames)
    path = OUT / name
    frames[0].save(path, save_all=True, append_images=frames[1:], duration=delays, loop=0, optimize=True)
    print(name, len(frames), "frames", round(sum(delays) / 1000, 2), "s", round(path.stat().st_size / 1024), "KB")


# ---------------- Developing: 12 frames, constant speed, jumps back to the start
frames, delays = [], []
for i in range(12):
    im, d = scene(1.0)
    y = lerp(350, 215, i / 11)            # the same step every frame (no easing)
    turtle(d, 200, y)
    d.text((10 * S, 10 * S), "Sandy Bay", font=font(11, bold=False), fill=(255, 255, 255))   # small, hard to read
    frames.append(im)
    delays.append(200)
save("gif_developing.gif", frames, delays)

# ---------------- Proficient: smooth easing, text fades in, smooth loop
frames, delays = [], []
N = 28
for i in range(N):
    t = i / (N - 1)
    im, d = scene(1.0, wave_shift=t * 2 * math.pi)
    y = lerp(350, 210, ease(min(1, t / 0.7)))
    if t > 0.85:                           # fades into the sea
        pass
    turtle(d, 200, y, flip=math.sin(i * 1.2))
    a = max(0, min(1, (t - 0.45) / 0.3))
    if a > 0:
        text(d, "SANDY BAY", 30, 38, mix((120, 200, 240), (255, 255, 255), a), shadow=a > 0.6)
    frames.append(im)
    delays.append(100)
# hold on the title, then fade back to the start so the loop is smooth
delays[-1] = 1000
for k in range(1, 4):
    frames.append(Image.blend(frames[N - 1], frames[0], k / 4))
    delays.append(100)
save("gif_proficient.gif", frames, delays)

# ---------------- Advanced: a full story (night to sunrise), anticipation, secondary action, splash, smooth loop
frames, delays = [], []
N = 52
for i in range(N):
    t = i / (N - 1)
    day = min(1, t / 0.45)                 # opening: the sun rises
    im, d = scene(day, wave_shift=t * 4 * math.pi)
    # anticipation: the turtle squashes down before it moves
    if t < 0.3:
        y, squash, flip = 355, 1.0 - 0.15 * math.sin(math.pi * t / 0.3), 0
    elif t < 0.75:                         # development: crawl with slow in and slow out
        k = ease((t - 0.3) / 0.45)
        y, squash, flip = lerp(355, 222, k), 1.0, math.sin(i * 1.3)
    else:
        y, squash, flip = 222, 1.0, 0
    if t < 0.82:
        turtle(d, 200, y, squash=squash, flip=flip, day=max(0.3, day))
    else:                                  # closure: a splash as it swims away
        r = (t - 0.82) / 0.18
        for k in range(3):                 # follow through: ripples keep spreading
            rr = (18 + 40 * r + k * 14) * S
            d.ellipse([200 * S - rr, 215 * S - rr * 0.4, 200 * S + rr, 215 * S + rr * 0.4],
                      outline=(255, 255, 255), width=max(1, int(3 * S * (1 - r))))
    a = max(0, min(1, (t - 0.55) / 0.2))
    if a > 0:
        text(d, "SANDY BAY", 24, 40, mix((120, 200, 240), (255, 255, 255), a))
        b = max(0, min(1, (t - 0.68) / 0.15))
        if b > 0:
            text(d, "Protect our turtles", 72, 20, mix((120, 200, 240), (255, 240, 150), b))
    frames.append(im)
    delays.append(80)
delays[-1] = 1200                          # hold the message
# fade back to night so the end leads into the start
last = frames[-1]
first = frames[0]
for k in range(1, 5):
    frames.append(Image.blend(last, first, k / 5))
    delays.append(100)
save("gif_advanced.gif", frames, delays)
