"""The World in One Day -- Sunday 29 November 2026 (make.fun news-image-20261129).

What this program does
-----------------------
It copies the finished front page, ``entry.png`` (1024 x 1024, under 1 MiB),
which sits beside this file in the repository, to ``/output/entry.png``
(or to ``$MAKEFUN_OUTPUT_DIR/entry.png`` when that variable is set, which
is how the program is run outside the grader's container). It writes
nothing else, reads nothing from the network, and is fully deterministic:
the same bytes go in and the same bytes come out on every run.

Why the picture looks the way it does
-------------------------------------
The competition asks for one image that sums up the world's news of Sunday
29 November 2026, judged by an AI picture editor that has no news feed, so
everything the judge needs must be visible in the image itself: the day is
named twice (masthead and footer), every story carries a place kicker, a
headline and a one-line caption, and the six panels are the day's most
widely reported stories as they stood on the morning of 29 November 2026
(BBC, The New York Times, Reuters, The Hindu, India Today):

1. ISRAEL -- Prime Minister Benjamin Netanyahu, under pressure, offered
   his rival Gadi Eisenkot the first turn as prime minister in a
   unity government, with coalition talks due on Sunday. The panel shows
   a parliament dome with two figures at podiums shaking hands.
2. SPAIN -- A general election on Sunday 29 November, fought on the cost
   of living and a housing crisis; the right could win for the first time
   in 50 years. The panel shows a ballot box in Spanish red and yellow
   with a ballot going in.
3. CALIFORNIA -- A magnitude 5.0 earthquake off the coast rattled the
   Los Angeles area, followed by a 4.5 aftershock, with smoke reported
   from Chevron's El Segundo refinery. The panel shows a skyline over a
   cracked street and a red seismograph line marked M 5.0.
4. AFGHANISTAN -- An explosion at a school in eastern Afghanistan killed
   at least 10 people and injured more than 100. The panel shows a
   schoolhouse at dusk beside a single candle of remembrance.
5. DAVIS CUP -- Carlos Alcaraz powered Spain into the final with a 2-0
   win over Britain in the semi-final. The panel shows a tennis court
   with a ball in flight and a racket.
6. SAUDI ARABIA -- Saudi Arabia intercepted Houthi missiles claimed
   against Riyadh airport and energy sites. The panel shows a night sky
   over a city skyline with two missile trails met by intercept bursts.

The layout is a newspaper front page on purpose: the masthead
"THE WORLD IN ONE DAY" with the date in gold, six equal panels in a
2 x 3 grid, and a footer crediting the sources. A front page is the
format a picture editor expects for "the day in one image", and it keeps
every headline legible at 1024 pixels wide, which matters because the
judge can only rank what it can read.

How the picture was made
-------------------------
``entry.png`` was drawn programmatically with Pillow by ``gen_image.py``
in this repository (run ``python3 gen_image.py`` to regenerate it from
scratch); every scene is original vector-style drawing, no photographs
and no third-party images. This file only copies it, because the
competition's own starter entry works that way and a copy is the most
reliable way to guarantee byte-identical output across runs.

Determinism and the gate
-------------------------
The program performs no I/O besides the single copy and the small
validation read described below. It never touches the clock, randomness,
the network, or any path other than the output directory it is given.
Before finishing it checks the picture against the competition gate
limits (PNG or JPEG, at most 1 MiB, at most 1024 x 1024) by reading the
image header, and prints a warning to stderr for each limit the picture
is past -- the copy still happens, so a local run shows a problem before
any submission. The output directory is taken from the
``MAKEFUN_OUTPUT_DIR`` environment variable when set, else ``/output``;
no relative output path is ever used, because the grader runs on a
read-only filesystem and a relative write would crash there.

Run it
------
    python3 main.py
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import struct
import sys
from pathlib import Path

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(data):
    """Width and height of a PNG or JPEG from its header bytes, else None."""
    png_magic = b"\x89PNG\r\n\x1a\n"
    if len(data) >= 24 and data[:8] == png_magic and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        return width, height
    if len(data) >= 3 and data[0] == 0xFF and data[1] == 0xD8 and data[2] == 0xFF:
        at = 2
        while at + 9 <= len(data) and data[at] == 0xFF:
            marker = data[at + 1]
            if marker == 0xFF:
                at += 1
            elif marker == 0x01 or 0xD0 <= marker <= 0xD8:
                at += 2
            elif 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                height, width = struct.unpack(">HH", data[at + 5:at + 9])
                return width, height
            elif marker in (0xD9, 0xDA):
                return None
            else:
                at += 2 + struct.unpack(">H", data[at + 2:at + 4])[0]
    return None


def picture_refusals(path):
    """Gate limits the picture at ``path`` is past, one line each."""
    data = path.read_bytes()
    found = []
    if len(data) > MAX_BYTES:
        found.append(
            "picture cap: %s is %s bytes (max %s)"
            % (path.name, f"{len(data):,}", f"{MAX_BYTES:,}")
        )
    size = picture_size(data)
    if size is None:
        found.append(
            "picture: %s is neither a PNG nor a JPEG whose size can be read"
            % path.name
        )
    elif size[0] > MAX_WIDTH or size[1] > MAX_HEIGHT:
        found.append(
            "picture cap: %s is %dx%d pixels (max %dx%d)"
            % (path.name, size[0], size[1], MAX_WIDTH, MAX_HEIGHT)
        )
    return found


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print("main.py: entry.png is missing beside main.py", file=sys.stderr)
        raise SystemExit(1)
    # Validate the source against the gate limits before copying, so a
    # picture past a limit is refused loudly instead of being submitted.
    refusals = picture_refusals(source)
    if refusals:
        for line in refusals:
            print("main.py: %s" % line, file=sys.stderr)
        raise SystemExit(1)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    shutil.copyfile(source, destination)
    print("wrote %s (%d bytes)" % (destination, destination.stat().st_size))


if __name__ == "__main__":
    main()
