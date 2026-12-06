#!/usr/bin/env python3
"""Build one standalone ZIP archive per skill for Claude.ai custom skill upload."""
from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"

def build_archives(output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    archives: list[Path] = []
    for skill_dir in sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir()):
        skill_file = skill_dir / "SKILL.md"
        if not skill_file.is_file():
            continue
        archive_path = output_dir / f"{skill_dir.name}.zip"
        with ZipFile(archive_path, "w", compression=ZIP_DEFLATED) as archive:
            for source in sorted(skill_dir.rglob("*")):
                if not source.is_file():
                    continue
                if any(part.startswith(".") or part == "__pycache__" for part in source.relative_to(skill_dir).parts):
                    continue
                if source.suffix in {".pyc", ".pyo"}:
                    continue
                archive_name = (Path(skill_dir.name) / source.relative_to(skill_dir)).as_posix()
                archive.write(source, archive_name)
        archives.append(archive_path)
    return archives

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "dist" / "claude-skills",
        help="Directory to receive one ZIP per skill (default: dist/claude-skills).",
    )
    args = parser.parse_args()
    archives = build_archives(args.output_dir.resolve())
    if not archives:
        parser.error("No skill directories containing SKILL.md were found.")
    for archive in archives:
        print(f"CREATED {archive.name} ({archive.stat().st_size} bytes)")
    print(f"TOTAL {len(archives)} skill archives")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
