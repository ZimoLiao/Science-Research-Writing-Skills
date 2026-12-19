"""Check the installable folder independently of the repository and book."""

import re
import shutil
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills" / "science-research-writing-skills"
LINK = re.compile(r"\[[^\]\n]*\]\(([^)]+)\)")


def check_links(page: Path, boundary: Path) -> set[Path]:
    targets = set()
    for link in LINK.findall(page.read_text(encoding="utf-8")):
        if boundary == ROOT and link.startswith("https://"):
            continue
        path, _, fragment = link.partition("#")
        assert not Path(path).is_absolute(), link
        target = (page.parent / path).resolve() if path else page
        assert target.is_relative_to(boundary), (page, link)
        assert target.is_file(), (page, link)
        if fragment:
            headings = re.findall(
                r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.MULTILINE
            )
            assert fragment in {h.lower().replace(" ", "-") for h in headings}, link
        targets.add(target)
    return targets


def check_install(folder: Path) -> None:
    entry = folder / "SKILL.md"
    prefix, header, body = entry.read_text(encoding="utf-8").split("---\n", 2)
    assert not prefix and body.strip()
    metadata = yaml.safe_load(header)
    name = metadata["name"]
    assert name == folder.name and len(name) <= 64
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)
    description = metadata["description"]
    assert isinstance(description, str) and 1 <= len(description.strip()) <= 1024
    assert isinstance(metadata.get("allowed-tools", ""), str)

    ui = yaml.safe_load((folder / "agents/openai.yaml").read_text(encoding="utf-8"))
    assert ui["interface"]["display_name"].strip()
    assert 25 <= len(ui["interface"]["short_description"]) <= 64
    assert not ui.get("dependencies")
    assert (folder / "LICENSE.txt").read_bytes() == (ROOT / "LICENSE.txt").read_bytes()

    pages = set(folder.rglob("*.md"))
    linked = check_links(entry, folder)
    assert pages - {entry} <= linked, pages - {entry} - linked
    for page in pages - {entry}:
        check_links(page, folder)
    print(f"Validated {name} with {len(pages) - 1} directly linked guides and assets.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    for readme in ROOT.glob("README*.md"):
        check_links(readme, ROOT)
    for path in SOURCE.rglob("*"):
        assert not path.is_symlink(), path
    with tempfile.TemporaryDirectory() as directory:
        check_install(shutil.copytree(SOURCE, Path(directory).resolve() / SOURCE.name))
