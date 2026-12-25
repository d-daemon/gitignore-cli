#!/usr/bin/env python3
"""Generate the gitignore-cli SVG banner"""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

SVG_CONTENT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 320" width="1280" height="320" role="img" aria-label="gitignore-cli">
  <title>gitignore-cli</title>
  <desc>Swiss International Typographic Style banner for gitignore-cli in the Tokyo Night night colorway.</desc>

  <style>
    .bg { fill: #1a1b26; }
    .panel { fill: #16161e; }
    .grid { stroke: #292e42; stroke-width: 1; }
    .rule-strong { stroke: #3b4261; stroke-width: 1.5; }
    .title {
      font-family: "Helvetica Neue", Helvetica, Inter, Arial, sans-serif;
      font-size: 96px;
      font-weight: 700;
      letter-spacing: -0.045em;
      fill: #c0caf5;
    }
    .title-accent { fill: #7aa2f7; }
    .meta {
      font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
      font-size: 13px;
      font-weight: 600;
      letter-spacing: 0.12em;
      fill: #565f89;
    }
    .meta-bright { fill: #a9b1d6; }
    .index {
      font-family: "Helvetica Neue", Helvetica, Inter, Arial, sans-serif;
      font-size: 12px;
      font-weight: 700;
      letter-spacing: 0.1em;
      fill: #565f89;
    }
    .sub {
      font-family: "Helvetica Neue", Helvetica, Inter, Arial, sans-serif;
      font-size: 18px;
      font-weight: 500;
      letter-spacing: 0.01em;
      fill: #9aa5ce;
    }
  </style>

  <!-- Base Canvas -->
  <rect class="bg" width="1280" height="320" />

  <!-- Right-side Swiss modular column -->
  <rect class="panel" x="960" y="0" width="320" height="320" />

  <!-- Mathematical Grid Lines -->
  <line class="grid" x1="64" y1="0" x2="64" y2="320" />
  <line class="grid" x1="384" y1="0" x2="384" y2="320" />
  <line class="grid" x1="672" y1="0" x2="672" y2="320" />
  <line class="rule-strong" x1="960" y1="0" x2="960" y2="320" />
  <line class="grid" x1="1216" y1="0" x2="1216" y2="320" />

  <line class="grid" x1="0" y1="64" x2="1280" y2="64" />
  <line class="rule-strong" x1="0" y1="240" x2="1280" y2="240" />

  <!-- Top Left Registration / Accent Bar -->
  <rect x="64" y="0" width="120" height="6" fill="#7aa2f7" />
  <rect x="184" y="0" width="40" height="6" fill="#bb9af7" />
  <rect x="224" y="0" width="20" height="6" fill="#7dcfff" />

  <!-- Top Metadata Row -->
  <text class="meta" x="64" y="42">SYS // <tspan class="meta-bright">git/.gitignore</tspan></text>
  <text class="meta" x="384" y="42">CLI // <tspan class="meta-bright">GI</tspan></text>
  <text class="meta" x="672" y="42">AUTHOR // <tspan class="meta-bright">d-daemon</tspan></text>
  <text class="meta" x="984" y="42">LANGUAGE // <tspan class="meta-bright">Rust</tspan></text>

  <!-- Primary Display Typography (Flush Left) -->
  <text class="title" x="60" y="182">gitignore<tspan class="title-accent">-cli</tspan></text>

  <!-- Bottom Row: Functional Description & Scope Index -->
  <text class="sub" x="64" y="286">Standalone template fetcher &amp; combiner for .gitignore</text>

  <g transform="translate(672, 272)">
    <rect x="0" y="0" width="8" height="8" fill="#7aa2f7" />
    <text class="index" x="16" y="8">ROOT</text>

    <rect x="82" y="0" width="8" height="8" fill="#bb9af7" />
    <text class="index" x="98" y="8">GLOBAL</text>

    <rect x="178" y="0" width="8" height="8" fill="#9ece6a" />
    <text class="index" x="194" y="8">COMMUNITY</text>
  </g>

  <!-- Right Panel: Geometric Swiss Motif (Abstract Ignore Rules) -->
  <g transform="translate(984, 88)">
    <!-- Row 1: Primary Blue Block + Circle -->
    <rect x="0" y="0" width="128" height="44" fill="#7aa2f7" />
    <circle cx="176" cy="22" r="22" fill="#24283b" stroke="#7dcfff" stroke-width="2" />
    <circle cx="176" cy="22" r="7" fill="#7dcfff" />

    <!-- Row 2: Diagonal / Split Module -->
    <rect x="0" y="56" width="60" height="32" fill="#bb9af7" />
    <rect x="72" y="56" width="136" height="32" fill="#24283b" />
    <line x1="72" y1="72" x2="208" y2="72" stroke="#565f89" stroke-width="2" />

    <!-- Row 3: Minimal Bars -->
    <rect x="0" y="100" width="96" height="12" fill="#9ece6a" />
    <rect x="108" y="100" width="44" height="12" fill="#e0af68" />
    <rect x="164" y="100" width="44" height="12" fill="#f7768e" />

    <rect x="0" y="122" width="152" height="6" fill="#3b4261" />
    <rect x="164" y="122" width="44" height="6" fill="#3b4261" />
  </g>

  <!-- Right Panel Footer Coordinates -->
  <text class="meta" x="984" y="286">XDG · CACHE · <tspan class="meta-bright">7D TTL</tspan></text>

  <!-- Crisp Outer Hairline Frame -->
  <rect x="0.5" y="0.5" width="1279" height="319" fill="none" stroke="#292e42" stroke-width="1" />
</svg>
"""


def render_png(svg_path: Path, png_path: Path) -> bool:
    png_path.parent.mkdir(parents=True, exist_ok=True)

    if shutil.which("rsvg-convert"):
        subprocess.run(
            ["rsvg-convert", "-w", "1280", "-h", "320", str(svg_path), "-o", str(png_path)],
            check=True,
        )
        return True

    if shutil.which("resvg"):
        subprocess.run(
            ["resvg", "-w", "1280", "-h", "320", str(svg_path), str(png_path)],
            check=True,
        )
        return True

    if shutil.which("inkscape"):
        subprocess.run(
            [
                "inkscape",
                str(svg_path),
                "--export-type=png",
                "--export-width=1280",
                "--export-height=320",
                f"--export-filename={png_path}",
            ],
            check=True,
        )
        return True

    return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate the gitignore-cli SVG banner.")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path("assets/banner.svg"),
        help="Output SVG path (default: assets/banner.svg)",
    )
    parser.add_argument(
        "--png",
        type=Path,
        default=None,
        help="Optional PNG export path (requires rsvg-convert, resvg, or inkscape)",
    )
    args = parser.parse_args()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(SVG_CONTENT.strip() + "\n", encoding="utf-8")
    print(f"Wrote {args.output}")

    if args.png is not None:
        if render_png(args.output, args.png):
            print(f"Rendered {args.png}")
        else:
            raise SystemExit(
                "No PNG renderer found (install librsvg/rsvg-convert, resvg, or inkscape)."
            )


if __name__ == "__main__":
    main()
