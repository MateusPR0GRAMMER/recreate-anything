#!/usr/bin/env python3
"""RA Diff: local RGB pixel comparison for authorized static images."""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageOps

MAX_PIXELS = 16_000_000
FORMATS = {"PNG", "JPEG", "WEBP"}


def load_rgb(path: Path) -> Image.Image:
    with Image.open(path) as source:
        if source.format not in FORMATS:
            raise ValueError(f"Formato não suportado: {source.format}")
        if source.width * source.height > MAX_PIXELS:
            raise ValueError(f"Imagem excede {MAX_PIXELS} pixels: {path.name}")
        if getattr(source, "n_frames", 1) != 1:
            raise ValueError(f"Imagem animada não suportada: {path.name}")
        oriented = ImageOps.exif_transpose(source)
        rgba = oriented.convert("RGBA")
        background = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
        return Image.alpha_composite(background, rgba).convert("RGB")


def compare(reference: Path, recreation: Path, output: Path, threshold: int = 8) -> dict:
    if not 0 <= threshold <= 255:
        raise ValueError("A tolerância deve estar entre 0 e 255.")
    if output.exists() or output.is_symlink():
        raise FileExistsError("Escolha um diretório de saída novo, sem sobrescrever arquivos.")
    a, b = load_rgb(reference), load_rgb(recreation)
    if a.size != b.size:
        raise ValueError(f"Dimensões diferentes: {a.size} vs {b.size}; não será feito redimensionamento.")
    w, h = a.size
    count = w * h
    delta = ImageChops.difference(a, b)
    r, g, blue = delta.split()
    maximum = ImageChops.lighter(ImageChops.lighter(r, g), blue)
    hist = maximum.histogram()
    exact = hist[0]
    within = sum(hist[:threshold + 1])
    abs_sum = sum((i % 256) * n for i, n in enumerate(delta.histogram()))
    report = {
        "engine": "RA Diff 0.1.0",
        "dimensions": {"width": w, "height": h},
        "pixels": count,
        "threshold_rgb_max_channel": threshold,
        "exact_matching_pixels": exact,
        "different_pixels": count - exact,
        "within_threshold_pixels": within,
        "above_threshold_pixels": count - within,
        "exact_match_percent": 100.0 * exact / count,
        "threshold_match_percent": 100.0 * within / count,
        "mean_absolute_error_rgb_0_255": abs_sum / (count * 3),
        "method": "8-bit RGB; maximum absolute channel difference per pixel; transparency composited over white; EXIF orientation applied; no alignment, resizing, ICC normalization, masks or SSIM",
        "limitations": "Pixel similarity is not perceptual, semantic, functional, legal or security validation.",
        "outputs": ["comparison.png", "overlay.png", "diff.png", "report.json"],
    }
    output.mkdir(parents=True, exist_ok=False)
    side = Image.new("RGB", (2 * w, h))
    side.paste(a, (0, 0))
    side.paste(b, (w, 0))
    side.save(output / "comparison.png")
    Image.blend(a, b, 0.5).save(output / "overlay.png")
    amplified = maximum.point([min(255, x * 4) for x in range(256)])
    zero = Image.new("L", maximum.size, 0)
    Image.merge("RGB", (amplified, zero, zero)).save(output / "diff.png")
    (output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("recreation", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--threshold", type=int, default=8)
    args = parser.parse_args()
    try:
        report = compare(args.reference, args.recreation, args.output, args.threshold)
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        print(f"RA Diff: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
