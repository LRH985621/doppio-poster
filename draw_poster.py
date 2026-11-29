"""Doppio poster, 1200x675, drawn with Pillow. Deterministic: no network,
no subprocess, no randomness, no timestamps. Run: python3 draw_poster.py"""
from PIL import Image, ImageDraw, ImageFont, ImageChops

WIDTH, HEIGHT = 1200, 675
BACKGROUND = "#F7F3EC"
PURPLE = "#3B2C56"
ORANGE = "#F0664A"
PEACH = "#F4A47E"
CREAM = "#F3EEE9"
MUTED_PURPLE = "#5A4A73"

FONT_PATH = "/home/hatch/workspace/makefun/doppio-poster/fonts/Outfit-Variable.ttf"
OUTPUT_PATH = "/home/hatch/workspace/makefun/doppio-poster/poster.png"


def load_font(size, weight=700):
    font = ImageFont.truetype(FONT_PATH, size)
    font.set_variation_by_axes([weight])
    return font


def draw_logo(image):
    """Official Doppio mark + wordmark, from the kit SVG geometry
    (viewBox 0 0 330 100), scaled 1.6x, at (56, 40).
    Circle 1: centre (42,46) r26 #3B2C56. Circle 2: centre (62,58) r22
    #F0664A. Their intersection: #F4A47E. Wordmark Outfit 700 size 50:
    "Dop" #3B2C56, "p" #F0664A, "io" #3B2C56, baseline y=68."""
    scale = 1.6
    x, y = 56, 40
    size = round(88 * scale)  # mark canvas covering both circles

    purple_circle = Image.new("L", (size, size), 0)
    orange_circle = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(purple_circle)
    d.ellipse((round(16 * scale), round(20 * scale),
               round(68 * scale), round(72 * scale)), fill=255)
    d = ImageDraw.Draw(orange_circle)
    d.ellipse((round(40 * scale), round(36 * scale),
               round(84 * scale), round(80 * scale)), fill=255)
    intersection = ImageChops.multiply(purple_circle, orange_circle)

    mark = Image.new("RGB", (size, size), BACKGROUND)
    md = ImageDraw.Draw(mark)
    md.bitmap((0, 0), purple_circle, fill=PURPLE)
    md.bitmap((0, 0), orange_circle, fill=ORANGE)
    md.bitmap((0, 0), intersection, fill=PEACH)
    image.paste(mark, (x, y))

    draw = ImageDraw.Draw(image)
    word_font = load_font(round(50 * scale), 700)
    baseline_y = y + round(68 * scale)
    text_x = x + round(100 * scale)
    for text, color in (("Dop", PURPLE), ("p", ORANGE), ("io", PURPLE)):
        draw.text((text_x, baseline_y), text, font=word_font,
                  fill=color, anchor="ls")
        text_x += draw.textlength(text, font=word_font)


def draw_check(draw, x, y):
    """Vector checkmark (no font glyph dependency), orange, ~18x14 px."""
    draw.line([(x, y + 8), (x + 6, y + 14), (x + 18, y)],
              fill=ORANGE, width=4, joint="curve")


def draw_centered_text(draw, text, y, font, color):
    width = draw.textlength(text, font=font)
    draw.text(((WIDTH - width) / 2, y), text, font=font, fill=color)


def draw_demo_card(draw):
    """Mock 'after the meeting' card: summary, action items, Ask Doppio.
    Only the kit's listed features, no invented content."""
    x0, y0, x1, y1 = 800, 200, 1144, 520
    draw.rounded_rectangle((x0, y0, x1, y1), radius=16,
                           fill="#FFFFFF", outline="#E5DDD2", width=2)
    ix = x0 + 24
    draw.text((ix, y0 + 20), "AFTER THE MEETING",
              font=load_font(18, 700), fill=MUTED_PURPLE)
    draw.line((ix, y0 + 52, x1 - 24, y0 + 52), fill="#E5DDD2", width=2)
    draw.text((ix, y0 + 66), "Summary", font=load_font(24, 700), fill=PURPLE)
    draw.text((ix, y0 + 98), "Launch moved to Friday.",
              font=load_font(22, 700), fill=MUTED_PURPLE)
    draw.text((ix, y0 + 136), "Action items", font=load_font(24, 700), fill=PURPLE)
    draw.text((ix, y0 + 168), "\u2022  Update the timeline",
              font=load_font(22, 700), fill=MUTED_PURPLE)
    draw.text((ix, y0 + 196), "\u2022  Share notes with the team",
              font=load_font(22, 700), fill=MUTED_PURPLE)
    draw.text((ix, y0 + 234), "Ask Doppio", font=load_font(24, 700), fill=PURPLE)
    draw.text((ix, y0 + 266), "\u201cWhat did we decide?\u201d",
              font=load_font(22, 700), fill=MUTED_PURPLE)
    draw.text((ix, y0 + 292), "\u2192 answered at 12:04",
              font=load_font(22, 700), fill=ORANGE)


def main():
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw_logo(image)
    draw = ImageDraw.Draw(image)

    headline_font = load_font(64, 700)
    draw.text((56, 206), "Your meeting notes,", font=headline_font, fill=PURPLE)
    draw.text((56, 278), "in 60+ languages.", font=headline_font, fill=PURPLE)

    subline_font = load_font(28, 700)
    draw.text((56, 352), "Bangla + English, even mid-sentence.",
              font=subline_font, fill=MUTED_PURPLE)
    draw.text((56, 388), "No bot joins. Audio is never kept.",
              font=subline_font, fill=MUTED_PURPLE)

    bullet_font = load_font(26, 700)
    bullet_rows = [
        "Summary + action items right after the meeting",
        "Speaker labels on every line",
        "Ask Doppio \u2014 answers with timestamps",
    ]
    for y, text in zip((432, 470, 508), bullet_rows):
        draw_check(draw, 58, y + 4)
        draw.text((90, y), text, font=bullet_font, fill=PURPLE)

    draw_demo_card(draw)

    draw.rectangle((0, 560, WIDTH, HEIGHT), fill=PURPLE)
    draw_centered_text(draw, "Try free: heydoppio.com/?ref=makefun",
                       578, load_font(30, 700), CREAM)
    draw_centered_text(draw, "2 hours a month, no card  \u00b7  @heydoppio",
                       625, load_font(22, 700), PEACH)

    image.save(OUTPUT_PATH, format="PNG", optimize=False)


if __name__ == "__main__":
    main()
