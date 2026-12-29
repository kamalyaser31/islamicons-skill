#!/usr/bin/env python3
"""Search and extract framed SVG icons from islamicons (checkout or npm package)."""

from __future__ import annotations

import argparse
import configparser
import json
import math
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

DEFAULT_STROKE_WIDTH = 1.5
RAW_STROKE_WIDTH = 2.0
NPM_STROKE_WIDTH = 1.5  # @islamicons/svg ships its files already framed
NPM_PACKAGE = Path("node_modules") / "@islamicons" / "svg"
CENTRE = 12.0
PARAM_COUNTS = {
    "m": 2,
    "l": 2,
    "h": 1,
    "v": 1,
    "c": 6,
    "s": 4,
    "q": 4,
    "t": 2,
    "a": 7,
    "z": 0,
}
NUMBER_RE = re.compile(r"^[\s,]*(-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?)")
ARC_FLAG_RE = re.compile(r"^[\s,]*([01])")
COMMAND_RE = re.compile(r"^[\s,]*([MmLlHhVvCcSsQqTtAaZz])")
POSITION_ATTRS = {"cx", "cy", "x", "y", "x1", "y1", "x2", "y2"}
LENGTH_ATTRS = {"r", "rx", "ry", "width", "height"}
ARABIC_MARKS_RE = re.compile(r"[\u064b-\u065f\u0670\u0640]")
SHAPE_RE = re.compile(
    r"<(path|circle|ellipse|rect|line|polyline|polygon)\b([^>]*?)(\/?)>"
)
ATTR_RE = re.compile(r'([\w-]+)="([^"]*)"')
SVG_INNER_RE = re.compile(r"<svg\b[^>]*>(.*)</svg>", re.S)


def _skill_dir() -> Path:
    return Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Library:
    """Icon files and metadata, whichever source they come from."""

    icons_dir: Path
    categories: list[dict[str, Any]]
    icons: dict[str, dict[str, Any]]
    base_stroke: float
    is_npm: bool

    def meta(self, name: str) -> dict[str, Any]:
        if name not in self.icons:
            raise FileNotFoundError(f"Icon not found: {name}")
        return self.icons[name]


def _configured_repo(cli_repo: str | None) -> Path | None:
    """Return the checkout set by --repo, ISLAMICONS_DIR or config.local.ini."""
    explicit = cli_repo or os.environ.get("ISLAMICONS_DIR")
    if explicit:
        return Path(explicit).expanduser()
    parser = configparser.ConfigParser()
    parser.read(_skill_dir() / "config.local.ini", encoding="utf-8-sig")
    raw = parser.get("paths", "repo", fallback="").strip()
    return _skill_dir() / Path(raw).expanduser() if raw else None


def _find_npm_package(start: Path) -> Path | None:
    """Look for an installed @islamicons/svg in start and its parent folders."""
    for folder in (start, *start.parents):
        if (folder / NPM_PACKAGE / "icons.json").is_file():
            return folder / NPM_PACKAGE
    return None


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_library(cli_repo: str | None) -> Library:
    """Load the configured checkout, or else the project's npm package."""
    repo = _configured_repo(cli_repo)
    if repo:
        icons_dir = repo / "icons"
        if not (icons_dir / "_categories.json").is_file():
            raise FileNotFoundError(
                f"Invalid islamicons repo (missing icons/_categories.json): {repo}"
            )
        icons = {
            path.stem: _read_json(path)
            for path in sorted(icons_dir.glob("*.json"))
            if path.name != "_categories.json"
        }
        categories = _read_json(icons_dir / "_categories.json")
        return Library(icons_dir, categories, icons, RAW_STROKE_WIDTH, False)
    package = _find_npm_package(Path.cwd())
    if package:
        data = _read_json(package / "icons.json")
        return Library(
            package / "icons",
            data["categories"],
            data["icons"],
            NPM_STROKE_WIDTH,
            True,
        )
    raise FileNotFoundError(
        "No islamicons source found. Either install @islamicons/svg in the project "
        "and run from its folder, or clone the islamicons repository and set --repo, "
        f"ISLAMICONS_DIR, or [paths] repo in {_skill_dir() / 'config.local.ini'}."
    )


def normalize_text(text: str) -> str:
    """Normalize Arabic and Latin text for forgiving search matching."""
    text = text.lower().strip()
    text = ARABIC_MARKS_RE.sub("", text)
    replacements = {
        "أ": "ا",
        "إ": "ا",
        "آ": "ا",
        "ٱ": "ا",
        "ة": "ه",
        "ى": "ي",
        "ؤ": "و",
        "ئ": "ي",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    return text


def _token_variants(token: str) -> tuple[str, ...]:
    if len(token) > 3 and token.startswith("ال") and "\u0600" <= token[0] <= "\u06ff":
        return (token, token[2:])
    return (token,)


def _format_num(value: float) -> str:
    text = f"{round(value * 10000) / 10000:g}"
    return "0" if text == "-0" else text


def _parse_path(d: str) -> list[tuple[str, list[float]]]:
    segments: list[tuple[str, list[float]]] = []
    rest = d
    command: str | None = None
    while rest.strip():
        match = COMMAND_RE.match(rest)
        if match:
            command = match.group(1)
            end = match.end()
            rest = rest[end:]
        elif not command:
            raise ValueError(f"path data must start with a command: {d}")
        count = PARAM_COUNTS[command.lower()]
        args: list[float] = []
        for idx in range(count):
            pattern = (
                ARC_FLAG_RE if command.lower() == "a" and idx in (3, 4) else NUMBER_RE
            )
            num_match = pattern.match(rest)
            if not num_match:
                raise ValueError(f"bad {command} arguments in: {d}")
            args.append(float(num_match.group(1)))
            end = num_match.end()
            rest = rest[end:]
        segments.append((command, args))
        if command == "M":
            command = "L"
        elif command == "m":
            command = "l"
        elif count == 0:
            command = None
    return segments


def _arc_radii_ratio(
    start: tuple[float, float], end: tuple[float, float], args: list[float]
) -> float:
    rx, ry, rotation = args[0], args[1], args[2]
    if not rx or not ry:
        return 0.0
    angle = math.radians(rotation)
    half_dx = (start[0] - end[0]) / 2.0
    half_dy = (start[1] - end[1]) / 2.0
    x1 = math.cos(angle) * half_dx + math.sin(angle) * half_dy
    y1 = -math.sin(angle) * half_dx + math.cos(angle) * half_dy
    return (x1 * x1) / (rx * rx) + (y1 * y1) / (ry * ry)


def _scale_path(d: str, scale: float) -> str:
    x = 0.0
    y = 0.0
    start_x = 0.0
    start_y = 0.0
    out_parts: list[str] = []
    for idx, (command, args) in enumerate(_parse_path(d)):
        lower = command.lower()
        relative = command == lower and not (idx == 0 and lower == "m")
        from_pt = (x, y)
        if lower == "z":
            x, y = start_x, start_y
            out_parts.append(command)
            continue
        if lower == "h":
            x = (x + args[0]) if relative else args[0]
        elif lower == "v":
            y = (y + args[0]) if relative else args[0]
        elif lower == "a":
            x = (x + args[5]) if relative else args[5]
            y = (y + args[6]) if relative else args[6]
        else:
            x = (x + args[-2]) if relative else args[-2]
            y = (y + args[-1]) if relative else args[-1]
        if lower == "m":
            start_x, start_y = x, y

        def _pt(val: float, is_rel: bool = relative) -> float:
            return val * scale if is_rel else CENTRE + (val - CENTRE) * scale

        if lower == "a":
            rx, ry, rotation, large_arc, sweep, ax, ay = args
            ratio = _arc_radii_ratio(from_pt, (x, y), args)
            spans_chord = abs(ratio - 1.0) <= 1e-6

            def _rad(r: float, is_semi: bool = spans_chord) -> float:
                if is_semi:
                    return math.floor((r * scale - 0.0002) * 10000) / 10000
                return r * scale

            vals = [
                _format_num(_rad(rx)),
                _format_num(_rad(ry)),
                _format_num(rotation),
                str(int(large_arc)),
                str(int(sweep)),
                _format_num(_pt(ax)),
                _format_num(_pt(ay)),
            ]
            out_parts.append(f"{command}{' '.join(vals)}")
        else:
            vals = [_format_num(_pt(v)) for v in args]
            out_parts.append(f"{command}{' '.join(vals)}")
    return "".join(out_parts)


def frame_svg(
    raw_svg: str,
    name: str,
    size: int = 24,
    stroke_width: float = DEFAULT_STROKE_WIDTH,
    color: str = "currentColor",
    base_stroke: float = RAW_STROKE_WIDTH,
) -> str:
    """Scale an SVG drawn at base_stroke to islamicons frame.js presentation rules."""
    match = SVG_INNER_RE.search(raw_svg)
    if not match:
        raise ValueError(f"Could not extract <svg> inner markup for '{name}'.")
    inner = match.group(1).strip()
    # A raw file is unscaled (1.1 - 2 / 20 = 1); an npm file already carries its scale.
    scale = (1.1 - stroke_width / 20.0) / (1.1 - base_stroke / 20.0)

    def _replace_shape(shape_match: re.Match[str]) -> str:
        tag, attrs, close = shape_match.groups()

        def _replace_attr(attr_match: re.Match[str]) -> str:
            whole, attr_name, value = (
                attr_match.group(0),
                attr_match.group(1),
                attr_match.group(2),
            )
            if attr_name == "d":
                return f'd="{_scale_path(value, scale)}"'
            if attr_name == "points":
                nums = [float(n) for n in re.split(r"[\s,]+", value.strip()) if n]
                scaled = " ".join(
                    _format_num(CENTRE + (n - CENTRE) * scale) for n in nums
                )
                return f'points="{scaled}"'
            if attr_name in POSITION_ATTRS:
                scaled_pos = _format_num(CENTRE + (float(value) - CENTRE) * scale)
                return f'{attr_name}="{scaled_pos}"'
            if attr_name in LENGTH_ATTRS:
                return f'{attr_name}="{_format_num(float(value) * scale)}"'
            return whole

        new_attrs = ATTR_RE.sub(_replace_attr, attrs)
        return f"<{tag}{new_attrs}{close}>"

    framed = SHAPE_RE.sub(_replace_shape, inner)
    if color != "currentColor":
        framed = framed.replace('fill="currentColor"', f'fill="{color}"')
    body = re.sub(r"\s*>\s*<", ">\n  <", framed)
    stroke_str = _format_num(stroke_width)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{color}" '
        f'stroke-width="{stroke_str}" stroke-linecap="round" stroke-linejoin="round" '
        f'overflow="visible" class="islamicon islamicon-{name}">\n  {body}\n</svg>'
    )


def build_category_map(categories: list[dict[str, Any]]) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for cat in categories:
        for icon_name in cat["icons"]:
            mapping[icon_name] = cat["id"]
    return mapping


def search_icons(library: Library, query: str, limit: int) -> list[dict[str, Any]]:
    """Search icons across name, titles, tags, and descriptions."""
    tokens = [t for t in normalize_text(query).split() if t]
    if not tokens:
        return []
    cat_map = build_category_map(library.categories)
    scored: list[tuple[int, str, dict[str, Any]]] = []
    for name, meta in library.icons.items():
        title_ar = normalize_text(meta.get("title", ""))
        title_en = normalize_text(meta.get("title_en", ""))
        tags_norm = [normalize_text(t) for t in meta.get("tags", [])]
        about_norm = normalize_text(
            f"{meta.get('about', '')} {meta.get('about_en', '')}"
        )
        name_norm = name.lower()
        haystack = " ".join([name_norm, title_ar, title_en, *tags_norm, about_norm])
        # Support stripping leading definite article for Arabic matches.
        if not all(any(v in haystack for v in _token_variants(tok)) for tok in tokens):
            continue
        score = 0
        q_norm = normalize_text(query)
        if q_norm in (name_norm, title_ar, title_en):
            score += 100
        elif any(
            q_norm.startswith(f) or f.startswith(q_norm)
            for f in (name_norm, title_ar, title_en)
            if f
        ):
            score += 60
        for tok in tokens:
            variants = _token_variants(tok)
            if any(v == name_norm or v == title_ar or v == title_en for v in variants):
                score += 30
            elif any(
                v in name_norm or v in title_ar or v in title_en for v in variants
            ):
                score += 15
            elif any(v in tag for v in variants for tag in tags_norm):
                score += 10
            elif any(v in about_norm for v in variants):
                score += 3
        scored.append(
            (
                -score,
                name,
                {
                    "name": name,
                    "category": cat_map.get(name, ""),
                    "title": meta.get("title", ""),
                    "title_en": meta.get("title_en", ""),
                    "tags": meta.get("tags", []),
                },
            )
        )
    scored.sort(key=lambda item: (item[0], item[1]))
    return [item[2] for item in scored[:limit]]


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Search and extract SVG icons from an islamicons source."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--categories", action="store_true", help="List all icon categories."
    )
    group.add_argument("--category", help="List icons inside a category id.")
    group.add_argument("--search", help="Search icons by Arabic or English keyword.")
    group.add_argument("--get", help="Get icon metadata and SVG by icon name.")
    parser.add_argument("--repo", help="Path to an islamicons clone.")
    parser.add_argument(
        "--limit", type=int, default=20, help="Max search results (default: 20)."
    )
    parser.add_argument(
        "--size", type=int, default=24, help="SVG width/height (default: 24)."
    )
    parser.add_argument(
        "--stroke",
        type=float,
        default=DEFAULT_STROKE_WIDTH,
        help="Framed SVG stroke-width (default: 1.5; use 1.4 at 16px).",
    )
    parser.add_argument(
        "--color", default="currentColor", help="SVG stroke/fill color."
    )
    parser.add_argument(
        "--raw", action="store_true", help="Return untouched stroke-width 2 SVG."
    )
    parser.add_argument(
        "--only",
        choices=("both", "svg", "meta"),
        default="both",
        help="Output selection for --get (default: both).",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    return parser.parse_args()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    args = _parse_args()
    try:
        library = load_library(args.repo)
        categories = library.categories

        if args.categories:
            summary = [
                {
                    "id": c["id"],
                    "title": c["title"],
                    "title_en": c["title_en"],
                    "count": len(c["icons"]),
                }
                for c in categories
            ]
            if args.json:
                print(json.dumps(summary, ensure_ascii=False, indent=2))
            else:
                for item in summary:
                    print(
                        f"{item['id']} ({item['count']}): "
                        f"{item['title']} / {item['title_en']}"
                    )
            return 0

        if args.category:
            cat = next((c for c in categories if c["id"] == args.category), None)
            if not cat:
                valid = ", ".join(c["id"] for c in categories)
                raise ValueError(f"Unknown category '{args.category}'. Valid: {valid}")
            items = []
            for icon_name in cat["icons"]:
                meta = library.meta(icon_name)
                items.append(
                    {
                        "name": icon_name,
                        "title": meta.get("title", ""),
                        "title_en": meta.get("title_en", ""),
                    }
                )
            if args.json:
                print(json.dumps(items, ensure_ascii=False, indent=2))
            else:
                print(f"{cat['id']}: {cat['title']} / {cat['title_en']} ({len(items)})")
                for item in items:
                    print(f"- {item['name']}: {item['title']} / {item['title_en']}")
            return 0

        if args.search:
            results = search_icons(library, args.search, args.limit)
            if not results and library.is_npm:
                print(
                    "Note: the npm package has no icon descriptions, so only names, "
                    "titles and tags were searched. Try a synonym or --categories; "
                    "a clone of the islamicons repository searches descriptions too.",
                    file=sys.stderr,
                )
            if args.json:
                print(json.dumps(results, ensure_ascii=False, indent=2))
            elif not results:
                print("No icons matched.", file=sys.stderr)
                return 1
            else:
                for item in results:
                    print(
                        f"{item['name']} [{item['category']}]: "
                        f"{item['title']} / {item['title_en']}"
                    )
            return 0

        name = args.get.removesuffix(".svg").removesuffix(".json")
        if args.raw and library.is_npm:
            raise ValueError(
                "--raw needs a clone of the islamicons repository: the npm package "
                "has only the framed files, not the stroke-width 2 sources."
            )
        meta = library.meta(name)
        cat_map = build_category_map(categories)
        meta_out = {"name": name, "category": cat_map.get(name, ""), **meta}
        raw_svg = (
            (library.icons_dir / f"{name}.svg").read_text(encoding="utf-8").strip()
        )
        svg_out = (
            raw_svg
            if args.raw
            else frame_svg(
                raw_svg,
                name,
                size=args.size,
                stroke_width=args.stroke,
                color=args.color,
                base_stroke=library.base_stroke,
            )
        )
        if args.json:
            payload: dict[str, Any] = {}
            if args.only in ("both", "meta"):
                payload["meta"] = meta_out
            if args.only in ("both", "svg"):
                payload["svg"] = svg_out
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        elif args.only == "svg":
            print(svg_out)
        elif args.only == "meta":
            print(json.dumps(meta_out, ensure_ascii=False, indent=2))
        else:
            print(
                f"{name} [{meta_out['category']}]: "
                f"{meta_out['title']} / {meta_out['title_en']}"
            )
            if meta_out.get("tags"):
                print(f"tags: {', '.join(meta_out['tags'])}")
            if meta_out.get("about"):
                print(f"about: {meta_out['about']}")
            print(svg_out)
        return 0
    except (FileNotFoundError, ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
