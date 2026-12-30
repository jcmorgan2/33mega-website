"""Render a short technical animation of Ceph file, block and object services."""

import math
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "public/images"
WIDTH, HEIGHT, FPS, SECONDS = 1200, 720, 20, 10
INK = (36, 40, 43)
MUTED = (88, 101, 108)
LINE = (215, 225, 228)
WHITE = (255, 255, 255)
COLOURS = [(8, 135, 151), (166, 38, 105), (161, 115, 21)]
REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REGULAR, size)


def blend(a, b, amount):
    return tuple(round(x + (y - x) * amount) for x, y in zip(a, b))


def centred(draw, text, x, y, size, colour=INK, bold=False):
    draw.text((x, y), text, fill=colour, font=font(size, bold), anchor="mt")


def activity(t, index):
    start = 0.4 + index * 1.8
    if t < 6.2:
        return max(0.0, min(1.0, (t - start) / 0.25, (start + 2.0 - t) / 0.3))
    return min(1.0, (t - 6.2) / 0.35, (10 - t) / 0.4)


def point_on_path(points, fraction):
    lengths = [math.dist(a, b) for a, b in zip(points, points[1:])]
    distance = fraction * sum(lengths)
    for a, b, length in zip(points, points[1:], lengths):
        if distance <= length:
            part = distance / length
            return (a[0] + (b[0] - a[0]) * part, a[1] + (b[1] - a[1]) * part)
        distance -= length
    return points[-1]


def folder(draw, x, y, colour):
    draw.rounded_rectangle((x - 38, y - 29, x - 3, y - 9), radius=4, fill=colour)
    draw.rounded_rectangle((x - 38, y - 20, x + 38, y + 29), radius=5, fill=WHITE, outline=colour, width=3)
    draw.line((x - 28, y - 7, x + 27, y - 7), fill=colour, width=3)
    draw.line((x - 28, y + 6, x + 14, y + 6), fill=colour, width=3)


def disks(draw, x, y, colour):
    for shift in (14, 0, -14):
        draw.rectangle((x - 34, y + shift - 7, x + 34, y + shift + 7), fill=WHITE, outline=colour, width=3)
        draw.ellipse((x - 34, y + shift - 16, x + 34, y + shift), fill=WHITE, outline=colour, width=3)
        draw.arc((x - 34, y + shift - 1, x + 34, y + shift + 15), 0, 180, fill=colour, width=3)


def objects(draw, x, y, colour):
    for dx, dy in ((-18, -19), (18, -3), (-18, 15)):
        cx, cy = x + dx, y + dy
        draw.polygon([(cx, cy - 13), (cx + 18, cy - 4), (cx, cy + 5), (cx - 18, cy - 4)], fill=blend(WHITE, colour, .15), outline=colour, width=2)
        draw.polygon([(cx - 18, cy - 4), (cx, cy + 5), (cx, cy + 24), (cx - 18, cy + 15)], fill=blend(WHITE, colour, .08), outline=colour, width=2)
        draw.polygon([(cx, cy + 5), (cx + 18, cy - 4), (cx + 18, cy + 15), (cx, cy + 24)], fill=blend(WHITE, colour, .3), outline=colour, width=2)


def render(t):
    image = Image.new("RGB", (WIDTH, HEIGHT), WHITE)
    draw = ImageDraw.Draw(image)
    draw.text((52, 25), "33MEGA  /  STORAGE ARCHITECTURE", fill=MUTED, font=font(14, True))
    draw.text((52, 62), "One Ceph cluster. Three storage services.", fill=INK, font=font(37, True))
    draw.text((52, 111), "File, block and object access to a shared distributed storage foundation.", fill=MUTED, font=font(20))
    positions = [220, 600, 980]
    levels = [activity(t, index) for index in range(3)]
    titles = ["File", "Block", "Object"]
    descriptions = ["Shared files & datasets", "Virtual machines & volumes", "Applications & repositories"]
    protocols = ["CephFS", "RBD", "S3-compatible API / RGW"]
    paths = [[(220, 345), (220, 392), (570, 392), (570, 440)],
             [(600, 345), (600, 440)],
             [(980, 345), (980, 410), (630, 410), (630, 440)]]
    for index, (x, title, colour, level) in enumerate(zip(positions, titles, COLOURS, levels)):
        active_colour = blend((146, 159, 165), colour, .4 + .6 * level)
        centred(draw, title, x, 164, 26, INK, True)
        draw.ellipse((x - 59, 207, x + 59, 325), fill=blend(WHITE, colour, .04 + .06 * level))
        (folder, disks, objects)[index](draw, x, 258, active_colour)
        centred(draw, descriptions[index], x, 316, 18, MUTED)
        centred(draw, protocols[index], x, 344, 17, colour, True)
        # Protocol labels sit above the moving request and response paths.
        path = [(a, b + 28 if b == 345 else b) for a, b in paths[index]]
        draw.line(path, fill=blend(LINE, colour, .15 + .7 * level), width=3, joint="curve")
        for endpoint in (path[0], path[-1]):
            draw.ellipse((endpoint[0] - 3, endpoint[1] - 3, endpoint[0] + 3, endpoint[1] + 3), fill=active_colour)
        if level > .04:
            for offset in (0.0, .5):
                x1, y1 = point_on_path(path, (t * .56 + offset) % 1)
                x2, y2 = point_on_path(path, 1 - ((t * .56 + offset + .22) % 1))
                draw.ellipse((x1 - 6, y1 - 6, x1 + 6, y1 + 6), fill=blend(WHITE, colour, level))
                draw.ellipse((x2 - 4, y2 - 4, x2 + 4, y2 + 4), fill=WHITE, outline=blend(WHITE, colour, level), width=2)
    draw.rounded_rectangle((320, 440, 880, 644), radius=8, fill=(246, 249, 249), outline=(181, 199, 204), width=2)
    centred(draw, "Ceph storage cluster", 600, 459, 25, INK, True)
    for index, x in enumerate((430, 600, 770)):
        draw.rounded_rectangle((x - 62, 505, x + 62, 590), radius=5, fill=INK)
        for row in range(3):
            yy = 517 + row * 22
            draw.rounded_rectangle((x - 50, yy, x + 50, yy + 15), radius=2, fill=(63, 72, 78))
            for slot in range(5):
                draw.line((x - 40 + slot * 12, yy + 5, x - 40 + slot * 12, yy + 10), fill=(139, 157, 166), width=2)
            glow = .4 + .6 * (math.sin(t * 5 + row + index) + 1) / 2
            light = blend((65, 101, 104), COLOURS[0], glow * max(levels))
            draw.ellipse((x + 34, yy + 4, x + 40, yy + 10), fill=light)
        centred(draw, f"Node {index + 1:02}", x, 601, 15, MUTED)
    draw.line((355, 628, 845, 628), fill=(167, 191, 197), width=2)
    centred(draw, "RADOS distributed storage", 600, 660, 18, MUTED)
    draw.text((52, 690), "One platform", fill=MUTED, font=font(14))
    draw.text((1148, 690), "33mega.cloud", fill=MUTED, font=font(14), anchor="rt")
    return image


def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    poster = render(8.0)
    poster.save(OUTPUT / "ceph-file-block-object.png", optimize=True)
    palette = poster.quantize(colors=128)
    video = OUTPUT / "ceph-file-block-object.mp4"
    encoder = subprocess.Popen([
        "/opt/homebrew/bin/ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo",
        "-pixel_format", "rgb24", "-video_size", f"{WIDTH}x{HEIGHT}",
        "-framerate", str(FPS), "-i", "pipe:0", "-an", "-c:v", "libx264",
        "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(video),
    ], stdin=subprocess.PIPE)
    frames = []
    for index in range(FPS * SECONDS):
        frame = render(index / FPS)
        encoder.stdin.write(frame.tobytes())
        frames.append(frame.quantize(palette=palette, dither=Image.Dither.NONE))
    encoder.stdin.close()
    if encoder.wait() != 0:
        raise RuntimeError("Video encoding failed")
    gif = OUTPUT / "ceph-file-block-object.gif"
    frames[0].save(gif, save_all=True, append_images=frames[1:], duration=1000 // FPS,
                   loop=0, optimize=True, disposal=1)
    with Image.open(gif) as result:
        assert result.n_frames > 150
        assert result.size == (WIDTH, HEIGHT)
        assert result.info.get("loop") == 0
    for output in (gif, video):
        print(f"{output.name}: {output.stat().st_size / 1024 / 1024:.2f} MB")


if __name__ == "__main__":
    main()
