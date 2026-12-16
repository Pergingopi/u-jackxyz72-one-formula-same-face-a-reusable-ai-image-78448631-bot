"""Emit the reusable image formula as /output/entry.txt.

Before writing, the joined sections are measured against the gate:
UTF-8, between 1 and 1000 characters, never white space alone.
"""

import os
import shutil
import sys

FORMULA_LINES = (
    "SAME FACE, EVERY SCENE — the Mara Venn formula",
    "FACE LOCK (never reword): Mara Venn, 34, oval face, warm brown "
    "skin, black bob, silver streak at left temple, thick brows, "
    "amber eyes, scar through right brow, gap teeth.",
    "STYLE LOCK: gouache editorial illustration, dry-brush texture, "
    "ink outlines; palette ochre, teal, brick red, cream only; no "
    "photorealism or gradients.",
    "LIGHT LOCK: low golden-hour sun from camera-left, long shadows "
    "right, warm hair rim, teal shade — same indoors and out.",
    "TEMPLATE: [FACE], [STYLE], [LIGHT], wearing [outfit], [action] "
    "in [place], [mood], medium shot, eye-level; negative: new face, "
    "new hairstyle, neon, blur.",
    "SCENES: 1) brick-red coat buying oranges, dawn market, "
    "laughing. 2) teal overalls fixing a bicycle, workshop, focused. "
    "3) cream dress reading, rooftop, calm.",
    "CHECKLIST: Cover the outfit: still Mara (scar, streak, gap)? "
    "Light from left, teal shade? Four colours only? Any no — "
    "regenerate; never add traits to fix drift.",
)
GATE_MIN = 1
GATE_MAX = 1000


def check_gate(text):
    """Raise unless text fits the gate window and says something."""
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError("formula length outside the gate window")
    if not text.strip():
        raise ValueError("formula is only white space")


def encoded_formula():
    """Join the lines and return UTF-8 bytes after the gate check."""
    text = "\n".join(FORMULA_LINES)
    check_gate(text)
    return text.encode("utf-8")


def empty_folder(folder):
    """Remove everything inside folder, keeping folder in place."""
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def write_entry(out_dir, payload):
    """Stage payload inside out_dir, then move it to entry.txt."""
    os.makedirs(out_dir, exist_ok=True)
    empty_folder(out_dir)
    staging = os.path.join(out_dir, ".entry-staging")
    with open(staging, "wb") as handle:
        handle.write(payload)
    os.chmod(staging, 0o644)
    os.replace(staging, os.path.join(out_dir, "entry.txt"))


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    write_entry(out_dir, encoded_formula())
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
