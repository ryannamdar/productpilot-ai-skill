from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []

skill_path = ROOT / "SKILL.md"
readme_path = ROOT / "README.md"

if not skill_path.is_file():
    errors.append("Missing SKILL.md")
else:
    skill = skill_path.read_text(encoding="utf-8")
    if not skill.startswith("---\n"):
        errors.append("SKILL.md must start with YAML frontmatter")
    else:
        parts = skill.split("---", 2)
        if len(parts) < 3:
            errors.append("SKILL.md frontmatter is not closed")
        else:
            frontmatter = parts[1]
            name = re.search(r"^name:\s*([^\s]+)\s*$", frontmatter, re.M)
            description = re.search(r"^description:\s*(.+?)\s*$", frontmatter, re.M)
            if not name:
                errors.append("Missing frontmatter name")
            elif name.group(1) != ROOT.name:
                errors.append("Frontmatter name must match repository name")
            if not description or not description.group(1).strip():
                errors.append("Missing frontmatter description")
            elif len(description.group(1).strip()) > 1024:
                errors.append("Frontmatter description exceeds 1024 characters")

if not readme_path.is_file():
    errors.append("Missing README.md")
else:
    readme = readme_path.read_text(encoding="utf-8")
    if not re.search(r"^#\s+\S", readme, re.M):
        errors.append("README.md needs a top-level heading")
    for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", readme):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = target.split("#", 1)[0]
        if path and not (ROOT / path).exists():
            errors.append(f"Broken local README link: {target}")

for relative in ("references/discovery-and-validation.md",
                 "references/planning-and-specification.md",
                 "references/metrics-and-launches.md"):
    if not (ROOT / relative).is_file():
        errors.append(f"Missing reference guide: {relative}")

if errors:
    print("Validation failed:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("ProductPilot AI skill structure and links are valid.")
