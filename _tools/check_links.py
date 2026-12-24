"""Verify relative Markdown links and local CONTEXT catalog coverage."""
import re
from pathlib import Path
from urllib.parse import unquote
root = Path(__file__).resolve().parents[1]
errors = []
for path in root.rglob("*.md"):
    if any(part.startswith(".") for part in path.relative_to(root).parts):
        continue
    for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
        if link.startswith(("https://", "http://", "mailto:", "#")):
            continue
        target = (path.parent / unquote(link.split("#", 1)[0])).resolve()
        if not target.exists():
            errors.append(f"{path.relative_to(root)}: missing {link}")
for folder in root.iterdir():
    if folder.is_dir() and not folder.name.startswith(".") and not (folder / "CONTEXT.md").is_file():
        errors.append(f"{folder.name}: missing CONTEXT.md")
if errors:
    print("\n".join(errors))
    raise SystemExit(1)
print("PASS: linked paths and top-level catalogs resolve.")
