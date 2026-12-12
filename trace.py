"""Generate an evidence diagram directly from the transcription and the three keys."""

import argparse
from html import escape

from reproduce import HERE, encrypt, rotate, split

ink = "#142E3B"
rust = "#AB3822"
paper = "#FAF6E9"
mid = "#485D65"
mono = "DejaVu Sans Mono,monospace"
sans = "Liberation Sans,Arial,sans-serif"
serif = "Liberation Serif,Georgia,serif"


def render():
    slot, mark, body = split(471)
    source = "".join((HERE / "91.txt").read_text().split())
    assert len(source) == 225 and source[55:60] == mark.upper() and slot == 12
    order = encrypt(list(range(len(body))), rotate(5))
    indices = [order.index(j) + 1 for j in range(80, 89)]
    indices = [i + 5 if i > 55 else i for i in indices]
    word = "".join(source[i - 1] for i in indices)
    assert word == "EVAKUACIE"
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900" role="img" aria-labelledby="title description">',
        '<title id="title">Telegram 91, received 16 December 1944</title>',
        '<desc id="description">Nine letters at sheet positions '
        + ", ".join(map(str, indices))
        + " spell EVAKUACIE in the decipherment. The crossed-out group is included in the count.</desc>",
    ]

    def rect(x, y, w, h, fill):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>')

    def text(x, y, s, size=25, font=sans, color=ink, weight=400, anchor="start"):
        svg.append(
            f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>'
        )

    rect(0, 0, 1600, 900, paper)
    rect(0, 0, 1600, 12, rust)
    text(
        70,
        66,
        "TELEGRAM  91     /     SLOVAK NATIONAL ARCHIVE     /     HCPORTAL  471",
        24,
        sans,
        rust,
        700,
    )
    text(1530, 66, "BRATISLAVA     16 DEC 1944", 24, sans, rust, 700, "end")
    rect(70, 91, 1460, 2, ink)
    text(68, 164, "Nine letters hidden in a wartime telegram", 68, serif, ink, 700)
    text(
        70,
        213,
        "Each number below a highlighted letter gives its position on the sheet. Count the crossed-out group too.",
        29,
        sans,
        mid,
    )
    for row in range(5):
        y = 289 + 71 * row
        text(70, y, f"{1 + row * 45:03}", 22, mono, mid)
        for g in range(9):
            x = 175 + 153 * g
            start = 45 * row + 5 * g
            t = source[start : start + 5]
            if not any(start < i <= start + 5 for i in indices):
                text(x + 48, y, t, 35, mono, mid if start == 55 else ink, 400, "middle")
            else:
                for j, letter in enumerate(t):
                    i = start + j + 1
                    xx = x + 24 * j
                    if i in indices:
                        rect(xx - 13, y - 33, 26, 40, rust)
                        text(xx, y + 28, i, 20, mono, rust, 700, "middle")
                    text(
                        xx,
                        y,
                        letter,
                        35,
                        mono,
                        paper if i in indices else ink,
                        400,
                        "middle",
                    )
            if start == 55:
                svg.append(
                    f'<path d="M{x - 10} {y - 24}l116 20 M{x - 10} {y - 4}l116 -20" stroke="{rust}" stroke-width="3"/>'
                )
    rect(0, 630, 1600, 270, ink)
    text(70, 680, "DECRYPTED POSITIONS  81–89", 24, sans, paper, 700)
    text(1530, 680, "SLOVAK   /   “OF AN EVACUATION”", 24, sans, paper, 700, "end")
    for j, (letter, num) in enumerate(zip(word, indices)):
        x = 151 + 162 * j
        text(x, 796, letter, 104, serif, paper, 700, "middle")
        text(x, 855, num, 32, mono, "#FFB28F", 700, "middle")
    return "\n".join(svg + ["</svg>", ""])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    file = HERE / "trace.svg"
    s = render()
    if parser.parse_args().write:
        file.write_text(s)
    else:
        assert file.read_text() == s
        print("OK. Diagram matches the letter positions.")
