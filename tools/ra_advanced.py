#!/usr/bin/env python3
"""Optional local visual tools. Never installs packages or accesses the network."""
import argparse
import importlib
import importlib.metadata as metadata
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIMIT = 4_000_000


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def doctor():
    modules = {}
    for name, dist in [("PIL", "Pillow"), ("numpy", "numpy"), ("cv2", "opencv-python"), ("skimage", "scikit-image"), ("playwright.sync_api", "playwright")]:
        try:
            mod = importlib.import_module(name)
            try:
                version = metadata.version(dist)
            except metadata.PackageNotFoundError:
                version = getattr(mod, "__version__", None)
            modules[name] = {"importable": True, "version": version}
        except Exception as exc:
            modules[name] = {"importable": False, "reason": type(exc).__name__}
    commands = {name: bool(shutil.which(name)) for name in ["chromium", "chromium-browser", "google-chrome", "ffmpeg", "ffprobe", "node", "lighthouse"]}
    return {"modules": modules, "commands_on_path": commands, "vendored_pixelmatch": (ROOT / "vendor/pixelmatch/core.py").is_file(), "mode_hint": "hybrid" if modules["PIL"]["importable"] else "portable", "note": "Presence/import only; browser launch, executable health, native AI tools and permissions are not verified."}


def diff(reference, recreation, output, threshold=8, yiq=0.1, include_aa=False):
    from PIL import Image
    from ra_diff import compare, load_rgb
    if not 0 <= yiq <= 1:
        raise ValueError("YIQ threshold must be in [0,1]")
    rgb = compare(reference, recreation, output, threshold)
    a, b = load_rgb(reference), load_rgb(recreation)
    w, h = a.size
    result = {"rgb_report": "report.json", "pixels": w*h, "pixelmatch": {"status": "NOT_RUN"}, "ssim": {"status": "NOT_RUN"}}
    if w*h > LIMIT:
        for key in ("pixelmatch", "ssim"):
            result[key]["reason"] = "Optional metrics limited to 4 million pixels; RGB result retained."
    else:
        try:
            sys.path.insert(0, str(ROOT / "vendor"))
            try:
                from pixelmatch.core import pixelmatch
            finally:
                sys.path.pop(0)
            pixels = bytearray(w*h*4)
            different = pixelmatch(a.convert("RGBA").tobytes(), b.convert("RGBA").tobytes(), w, h, pixels, threshold=yiq, includeAA=include_aa)
            Image.frombytes("RGBA", (w, h), bytes(pixels)).save(output / "pixelmatch.png")
            result["pixelmatch"] = {"status": "PASS", "different_pixels": different, "match_percent": 100*(w*h-different)/(w*h), "threshold_yiq": yiq, "include_antialiasing_differences": include_aa, "output": "pixelmatch.png"}
        except Exception as exc:
            result["pixelmatch"] = {"status": "FAIL", "reason": str(exc)}
        try:
            import numpy as np
            from skimage.metrics import structural_similarity
            window = min(7, w, h)
            if window % 2 == 0:
                window -= 1
            if window < 3:
                raise ValueError("SSIM needs dimensions >= 3")
            score = float(structural_similarity(np.asarray(a), np.asarray(b), channel_axis=2, data_range=255, win_size=window))
            result["ssim"] = {"status": "PASS", "score": score, "data_range": 255, "window": window, "channel_axis": 2}
        except (ImportError, ValueError) as exc:
            result["ssim"]["reason"] = str(exc)
        except Exception as exc:
            result["ssim"] = {"status": "FAIL", "reason": str(exc)}
    result["note"] = "RGB, YIQ and SSIM are distinct metrics, not interchangeable percentages or proof of UI correctness."
    write_json(output / "advanced.json", result)
    return result


def vision(source, output):
    from PIL import Image, ImageFilter
    from ra_diff import load_rgb
    image = load_rgb(source)
    size = image.size
    image.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
    palette = image.quantize(colors=8)
    colors = palette.getpalette()
    result = {"original_size": list(size), "analysis_size": list(image.size), "dominant_colors": [{"rgb": colors[i*3:i*3+3], "sample_pixels": n} for n, i in sorted(palette.getcolors(), reverse=True)], "regions": [], "note": "Regions are image-space candidates, not DOM elements. Coordinates use analysis_size."}
    output.mkdir(parents=True, exist_ok=False)
    try:
        import cv2
        import numpy as np
        gray = cv2.cvtColor(np.asarray(image), cv2.COLOR_RGB2GRAY)
        edges = cv2.Canny(gray, 60, 150)
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        boxes = [cv2.boundingRect(c) for c in contours]
        result["regions"] = [list(r) for r in sorted((r for r in boxes if r[2]*r[3] >= 64), key=lambda r:r[2]*r[3], reverse=True)[:100]]
        Image.fromarray(edges).save(output / "edges.png")
        result["engine"] = "OpenCV Canny"
    except ImportError:
        image.convert("L").filter(ImageFilter.FIND_EDGES).save(output / "edges.png")
        result["engine"] = "Pillow FIND_EDGES (fallback; no contours)"
    write_json(output / "vision.json", result)
    return result


def motion(source, output, fps=2, seconds=10):
    if not 1 <= fps <= 4 or not 1 <= seconds <= 30:
        raise ValueError("fps 1-4, seconds 1-30")
    source = source.resolve(strict=True)
    if not source.is_file() or source.suffix.lower() not in {".mp4", ".mov", ".webm", ".mkv"} or source.stat().st_size > 200_000_000:
        raise ValueError("Expected local video <=200 MB (mp4/mov/webm/mkv)")
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("FFmpeg unavailable; use native video/frame analysis")
    output.mkdir(parents=True, exist_ok=False)
    command = [ffmpeg, "-nostdin", "-hide_banner", "-loglevel", "error", "-protocol_whitelist", "file,pipe", "-threads", "2", "-i", str(source), "-map", "0:v:0", "-an", "-sn", "-dn", "-t", str(seconds), "-vf", f"fps={fps},scale=960:960:force_original_aspect_ratio=decrease", "-frames:v", str(fps*seconds), "-threads", "1", str(output / "frame_%04d.png")]
    subprocess.run(command, check=True, timeout=90, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    frames = sorted(output.glob("frame_*.png"))
    if not frames:
        raise RuntimeError("No video frames extracted")
    result = {"engine": "FFmpeg", "requested_fps": fps, "max_seconds": seconds, "frames": [p.name for p in frames], "note": "Sampled frames, not exact CSS animation parameters. Timing is the requested sampling cadence."}
    write_json(output / "motion.json", result)
    return result


def lighthouse_report(source):
    if source.stat().st_size > 20_000_000:
        raise ValueError("Report exceeds 20 MB")
    data = json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not data.get("lighthouseVersion") or not isinstance(data.get("categories"), dict):
        raise ValueError("Expected a Lighthouse JSON report")
    return {"engine": "Lighthouse report import", "version": data["lighthouseVersion"], "fetch_time": data.get("fetchTime"), "categories": {k: v.get("score") for k, v in data["categories"].items() if isinstance(v, dict)}, "audits": {k: {"score": v.get("score"), "numeric_value": v.get("numericValue"), "numeric_unit": v.get("numericUnit")} for k, v in data.get("audits", {}).items() if isinstance(v, dict)}, "note": "Imported results; no audit executed or verified by RA."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("doctor")
    d = sub.add_parser("diff")
    d.add_argument("reference", type=Path); d.add_argument("recreation", type=Path)
    d.add_argument("--output", type=Path, required=True); d.add_argument("--threshold", type=int, default=8); d.add_argument("--yiq", type=float, default=0.1); d.add_argument("--include-aa", action="store_true")
    for name in ("vision", "motion"):
        p = sub.add_parser(name); p.add_argument("source", type=Path); p.add_argument("--output", type=Path, required=True)
        if name == "motion":
            p.add_argument("--fps", type=int, default=2); p.add_argument("--seconds", type=int, default=10)
    l = sub.add_parser("lighthouse-report"); l.add_argument("source", type=Path)
    args = parser.parse_args()
    try:
        if args.cmd == "doctor": result = doctor()
        elif args.cmd == "diff": result = diff(args.reference, args.recreation, args.output, args.threshold, args.yiq, args.include_aa)
        elif args.cmd == "vision": result = vision(args.source, args.output)
        elif args.cmd == "motion": result = motion(args.source, args.output, args.fps, args.seconds)
        else: result = lighthouse_report(args.source)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
        return 0
    except Exception as exc:
        print(f"RA {args.cmd}: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
