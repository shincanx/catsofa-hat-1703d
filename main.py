"""The Cushion Wore Itself.

A single square storybook scene about the oldest alibi in the house:
the cat did not do it, and the evidence is wearing itself as a hat.

The orange cat sits beside the wrecked sofa with enormous innocent
eyes, paws placed neatly together, tail curled in a tidy spiral, and
every stripe of its fur brushed into perfect order. On top of its
head, balanced like a flat cap from a country fair, rests one small
sofa cushion. The cushion, the cat's expression insists, climbed up
there entirely on its own and simply refused to come down.

Behind this blameless sitter, the sofa tells a different story. Its
seat sags into a deep defeated hollow. Long claw scratches rake down
the armrest in pale parallel lines. White stuffing bursts from torn
seams and drifts across the cushions like indoor snow. Loose orange
fur is scattered over the upholstery, the rug, and the floorboards,
matching the suspect's coat in a way that is surely pure coincidence.

The joke of the picture is the contrast between order and ruin: one
immaculate animal, one destroyed piece of furniture, and a cushion
promoted to millinery. Nothing in the frame accuses the cat out loud.
The stuffing does that quietly, the scratches do it in writing, and
the hat does it loudest of all, because only a cat who had been
inside the sofa could possibly come out wearing part of it.

This program is deliberately tiny. The artwork lives beside it as
scene.png, a 1024 by 1024 PNG kept under one mebibyte, and running
the script copies those exact bytes to entry.png inside the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output when
the variable is absent. No image is redrawn, resized, or recompressed
at runtime, so what was judged in the studio is what arrives.

The cat, for the record, remains innocent. The cushion wore itself.
"""

import os
import shutil
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_png(path: Path) -> None:
    header = path.read_bytes()[:24]
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path.name} is not a PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"{path.name} is {width}x{height}, expected 1024x1024")
    if path.stat().st_size > 1024 * 1024:
        raise ValueError(f"{path.name} exceeds the 1 MiB limit")


def main() -> None:
    source = Path(__file__).resolve().parent / "scene.png"
    validate_png(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
