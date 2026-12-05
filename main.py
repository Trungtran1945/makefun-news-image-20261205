"""Write one PNG image to /output/entry.png.

Program entry point for the make.fun program/v1 bounty. Fully offline and
deterministic: it copies the committed news.png next to this file byte for byte
to OUTPUT_DIR/entry.png (OUTPUT_DIR defaults to /output). Two runs always write
identical bytes. No network, no environment secrets, no inputs required.
"""
import os
import shutil
import sys

OUTPUT_NAME = "entry.png"
SOURCE_NAME = "news.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(source, destination)
    # Leave outputs readable by every user (grader runs as another user).
    try:
        os.chmod(destination, 0o644)
    except OSError:
        pass
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
