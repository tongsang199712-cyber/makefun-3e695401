"""One Image: Grandpa Napping Through His Own Birthday Surprise.

Copies the shipped picture (picture.png, 1024x1024) to /output/entry.png,
falling back to ./entry.png when /output is not writable.  The picture is
an original illustration made for this entry: a grandpa fast asleep in his
armchair, party hat slipped over one eye, while his family freezes
mid-surprise around him with cake, balloons and a shushing finger.
"""

import os


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "picture.png")
    with open(src, "rb") as fh:
        data = fh.read()
    # Write fresh bytes rather than copying the file, so no read-only mode
    # from the repository mount can leak into /output.
    try:
        os.makedirs("/output", exist_ok=True)
        dest = "/output/entry.png"
        with open(dest, "wb") as fh:
            fh.write(data)
    except OSError:
        with open("entry.png", "wb") as fh:
            fh.write(data)


if __name__ == "__main__":
    main()
