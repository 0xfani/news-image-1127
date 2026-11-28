"""Write the entry: one 1024x1024 front page of Friday 27 November 2026's world news.

The page was composed before this program runs, so the program's job is to check the
committed file and put it where the grader reads it. It needs no network, no packages
and no third-party code, and it writes the same bytes on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.join(HERE, "entry.png")
LIMIT = 1024 * 1024


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        if os.environ.get(name):
            return os.environ[name]
    return "/output"


def check(path):
    with open(path, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    size = os.path.getsize(path)
    if size > LIMIT:
        raise SystemExit("entry.png is %d bytes, over the 1 MiB limit" % size)
    return size


def main():
    size = check(ENTRY)
    target = os.path.join(output_dir(), "entry.png")
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    shutil.copyfile(ENTRY, target)
    print("wrote %s (%d bytes)" % (target, size))


if __name__ == "__main__":
    main()
