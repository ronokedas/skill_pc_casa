#!/usr/bin/env python3
"""Validate Skill PC Casa metadata, references and portability."""
from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []
checks: list[str] = []

def check(condition: bool, message: str) -> None:
    (checks if condition else errors).append(message)

def load_text(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")

manifest = json.loads(load_text("manifest.json"))
check(manifest.get("manifest_schema_version") == "1.0.0", "manifest schema version")
check(manifest.get("package", {}).get("version") == "1.2.0", "package version")

skills = manifest.get("skills", [])
ids = [item.get("id") for item in skills]
check(len(ids) == 7 and len(set(ids)) == 7, "seven unique skills")
check(sum(item.get("role") == "specialist" for item in skills) == 6, "six specialist skills")
check(sum(item.get("role") == "router" for item in skills) == 1, "one meta router")

dependency_ids = {item.get("id") for item in manifest.get("shared_dependencies", [])}
for item in skills:
    sid = item.get("id", "<missing-id>")
    paths = [item.get("path", ""), item.get("mini_prompt", ""), item.get("example", "")]
    for path in paths:
        check(bool(path) and (ROOT / path).is_file(), f"{sid}: referenced file exists")
    for dependency in item.get("dependencies", []):
        check(dependency in dependency_ids, f"{sid}: dependency declared")
    if not paths[0] or not (ROOT / paths[0]).is_file():
        continue
    content = load_text(paths[0])
    match = re.match(r"\A---\s*\n(.*?)\n---\s*\n", content, flags=re.DOTALL)
    check(match is not None, f"{sid}: YAML frontmatter exists")
    if match:
        frontmatter = match.group(1)
        name = re.search(r"(?m)^name:\s*([a-z0-9-]+)\s*$", frontmatter)
        description = re.search(r"(?m)^description:\s*(.+)$", frontmatter)
        check(bool(name and name.group(1) == sid), f"{sid}: frontmatter name matches")
        check(bool(name and len(name.group(1)) <= 64), f"{sid}: name length within native limit")
        check(bool(name and re.fullmatch(r"[a-z0-9-]+", name.group(1))), f"{sid}: name uses lowercase kebab-case")
        desc = description.group(1).strip() if description else ""
        check(desc.startswith("Use quando "), f"{sid}: actionable activation description")
        check(0 < len(desc) <= 200, f"{sid}: description within 200-character compatibility limit")
        check(item.get("description") == desc, f"{sid}: manifest description matches frontmatter")
    if item.get("role") == "specialist":
        check(bool(re.search(
            r"(?im)^##\s+\d+\.\s+.*(?:definição de pronto|definição de concluído|verificação final|padrão de qualidade)",
            content
        )), f"{sid}: explicit acceptance/readiness section")
    else:
        check("não execute" in content.lower() or "não executa" in content.lower(),
              f"{sid}: meta skill does not execute project changes")
        check("fallback portátil" in content.lower(), f"{sid}: standalone meta fallback")
        check("instalada isoladamente" in content.lower(), f"{sid}: standalone mode is explicitly handled")
    if item.get("example") and (ROOT / item["example"]).is_file():
        example = load_text(item["example"])
        check("Entrada" in example and "Saída esperada" in example,
              f"{sid}: example defines input and expected output")

for profile in manifest.get("profiles", []):
    path = profile.get("path", "")
    check(bool(path) and (ROOT / path).is_file(), f"profile exists: {path}")

for item in skills:
    content = load_text(item["path"])
    check(not re.search(
        r"CasaPC|dtechcasa|Taskplane|Codex|Caddy|VPS|firewall|túnel|RX 7900 XTX|Windows 11|PowerShell 5\.1",
        content,
        re.IGNORECASE
    ), f"{item['id']}: no maintainer-specific workstation coupling")

for item in skills:
    prompt = load_text(item["mini_prompt"])
    normalized_prompt = prompt.replace("\\", "/")
    expected_skill_path = item["path"]
    check(expected_skill_path in normalized_prompt,
          f"{item['id']}: mini-prompt routes to the manifest skill path")
    if item["role"] == "router":
        check("manifest.json" in prompt,
              f"{item['id']}: mini-prompt loads the manifest")
    check("não carregue" in prompt.lower(),
          f"{item['id']}: mini-prompt limits loaded skills")


# Run the real packager in a temporary directory and inspect every archive.
with tempfile.TemporaryDirectory(prefix="skill-pc-casa-") as temp_dir:
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "package_claude_skills.py"), "--output-dir", temp_dir],
        capture_output=True,
        text=True,
        check=False,
    )
    check(result.returncode == 0, "Claude packager command succeeds")
    archives = sorted(Path(temp_dir).glob("*.zip"))
    check(len(archives) == len(skills), "one Claude ZIP generated per skill")
    for archive_path in archives:
        with ZipFile(archive_path) as archive:
            names = archive.namelist()
        skill_root = archive_path.stem + "/"
        check(f"{skill_root}SKILL.md" in names, f"{archive_path.stem}: SKILL.md is at ZIP skill root")
        check(all(name.startswith(skill_root) for name in names), f"{archive_path.stem}: ZIP contains only its skill directory")
        check(not any("manifest.json" in name or "profiles/" in name for name in names),
              f"{archive_path.stem}: no repository-level files leak into skill ZIP")

readme = load_text("README.md")
check(len(readme.splitlines()) <= 75, "README is concise (75 lines or fewer)")
check("QUICKSTART.md" in readme and "manifest.json" in readme,
      "README links quickstart and manifest")
check((ROOT / "tests" / "validate_package.py").is_file(), "validator exists")
check((ROOT / "CLAUDE-COMPATIBILITY.md").is_file(), "Claude native installation guide exists")
check((ROOT / "tools" / "package_claude_skills.py").is_file(), "Claude ZIP packager exists")
check((ROOT / "LICENSE").is_file(), "MIT license exists")

print(f"PASS: {len(checks)} checks")
for result in checks:
    print(f"  OK  {result}")
if errors:
    print(f"FAIL: {len(errors)} checks")
    for error in errors:
        print(f"  ERR {error}")
    sys.exit(1)
print("RESULT: PASS")
