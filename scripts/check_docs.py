"""Docs lint: front matter, EN/FR parity, snippet references, scene stories. Run via `make check`."""

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SCENES = ROOT / "scenes"
TITLE_MAX = 60
DESCRIPTION_MAX = 155
# NOTE(gotcha): pages sorted alphabetically per language; their headings are compared as sets.
ORDER_FREE = {"glossary"}

SNIPPET = re.compile(r'^\s*--8<--\s+"([^"]+)"')
HEADING = re.compile(r"^(#{1,6})\s")
HEADING_ID = re.compile(r"\{[^}]*#([\w-]+)[^}]*\}\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")
STORY_OPEN = ("“", "«")
STORY_ATTR = "{ .f6a-story }"


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)


def split_front_matter(text: str) -> tuple[str | None, list[str]]:
    """Return (front matter source or None, body lines)."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, lines
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            return "\n".join(lines[1:i]), lines[i + 1 :]
    return None, lines


def check_front_matter(path: Path) -> list[str]:
    source, _ = split_front_matter(path.read_text(encoding="utf-8"))
    if source is None:
        return [f"{rel(path)}: missing front matter"]
    try:
        meta = yaml.safe_load(source)
    except yaml.YAMLError as e:
        return [f"{rel(path)}: front matter is not valid YAML ({str(e).splitlines()[0]})"]
    if not isinstance(meta, dict):
        return [f"{rel(path)}: front matter is not a mapping"]
    errors = []
    for key, limit in (("title", TITLE_MAX), ("description", DESCRIPTION_MAX)):
        value = meta.get(key)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{rel(path)}: front matter `{key}` missing or not a string")
        elif len(value) > limit:
            errors.append(f"{rel(path)}: front matter `{key}` is {len(value)} chars (max {limit})")
    return errors


def outline(path: Path) -> tuple[list[str], list[str]]:
    """Headings as `level#id` (text ignored) and snippet names, in order; fenced code is skipped."""
    _, lines = split_front_matter(path.read_text(encoding="utf-8"))
    headings, snippets = [], []
    in_fence = False
    for line in lines:
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if m := HEADING.match(line):
            hid = HEADING_ID.search(line)
            headings.append(f"h{len(m.group(1))}#{hid.group(1) if hid else ''}")
        elif m := SNIPPET.match(line):
            snippets.append(m.group(1))
    return headings, snippets


def check_parity(en: Path, fr: Path) -> list[str]:
    errors = []
    (en_h, en_s), (fr_h, fr_s) = outline(en), outline(fr)
    if en.name.removesuffix(".en.md") in ORDER_FREE:
        en_h, fr_h = sorted(en_h), sorted(fr_h)
    for kind, a, b in (("headings (level#id)", en_h, fr_h), ("snippets", en_s, fr_s)):
        if a == b:
            continue
        i = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        x = a[i] if i < len(a) else "<end>"
        y = b[i] if i < len(b) else "<end>"
        errors.append(f"{rel(fr)}: {kind} differ from {en.name} at #{i + 1}: en={x} fr={y}")
    return errors


def check_snippets(pages: list[Path], scenes_dir: Path) -> list[str]:
    errors = []
    used = set()
    for path in pages:
        lines = path.read_text(encoding="utf-8").splitlines()
        for n, line in enumerate(lines):
            m = SNIPPET.match(line)
            if not m:
                continue
            name = m.group(1)
            used.add(name)
            scene = scenes_dir / name
            if not scene.is_file():
                errors.append(f"{rel(path)}:{n + 1}: snippet `{name}` not found in scenes/")
                continue
            if 'class="f6a"' not in scene.read_text(encoding="utf-8"):
                continue
            story = lines[n + 1].strip() if n + 1 < len(lines) else ""
            attr = lines[n + 2].strip() if n + 2 < len(lines) else ""
            if not story.startswith(STORY_OPEN) or attr != STORY_ATTR:
                errors.append(
                    f"{rel(path)}:{n + 1}: animated scene `{name}` must be followed by a quoted story line"
                    f" (starting with “ or «) and `{STORY_ATTR}`"
                )
    for scene in sorted(scenes_dir.glob("*.html")):
        if scene.name not in used:
            errors.append(f"{rel(scene)}: never included in docs")
    return errors


def run(docs: Path = DOCS, scenes_dir: Path = SCENES) -> list[str]:
    pages = sorted(p for p in docs.rglob("*.md") if "_shorts" not in p.relative_to(docs).parts)
    errors = []
    for path in pages:
        errors += check_front_matter(path)
    for en in pages:
        if en.name.endswith(".en.md"):
            fr = en.with_name(en.name.removesuffix(".en.md") + ".fr.md")
            if fr.is_file():
                errors += check_parity(en, fr)
    errors += check_snippets(pages, scenes_dir)
    return errors


if __name__ == "__main__":
    problems = run()
    for p in problems:
        print(p, file=sys.stderr)
    if problems:
        print(f"check_docs: {len(problems)} problem(s)", file=sys.stderr)
        sys.exit(1)
    print("check_docs: OK")
