#!/usr/bin/env python3
"""Produce entry.jpg (1024x1024, under the 1 MiB gate cap) from the
AI-generated source picture stored beside this script.

The source is a 1024x1024 WebP; the gate accepts a whole PNG or JPEG at
/output/entry.png, and a quality-88 JPEG of this painterly image lands
well under 1,048,576 bytes while keeping the colors vivid.
"""

from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "media-generation-square-children-s-picture-book-0-731c0fd2-2ac4-4286-bd9f-09da04ca6fd4.webp"
TARGET = HERE / "entry.jpg"

img = Image.open(SOURCE).convert("RGB")
assert img.size == (1024, 1024), img.size
img.save(TARGET, "JPEG", quality=88, optimize=True)
print(f"wrote {TARGET.name}: {TARGET.stat().st_size} bytes, {img.size}")
