#!/usr/bin/env python3
"""Build portable and Doubao ZIPs from the same reviewed files. Python 3.9+."""
from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
# List each asset explicitly so local work and the large sample movies stay out.
COMMON = (
    "SKILL.md", "LICENSE", "references/review.md", "scripts/review.py",
    "assets/review.html", "examples/planter/demo.html", "examples/planter/review.json",
    "examples/planter/pause.svg", "examples/planter/ready.svg", "examples/planter/tomorrow.svg",
)
DOUBAO = '''metadata:
  display_name: "视频导演"
  display_description: "把一个想法变成可逐镜修改的短片方案，先看分镜、定角色、选声音，确认后再做整片。"
  icon: "./assets/icon.png"
  version: "1.0.0"
'''
TARGETS = {"video-director.zip": False, "video-director-doubao.zip": True}


def files(doubao):
    paths = COMMON + (("assets/icon.png",) if doubao else ())
    contents = {}
    for name in paths:
        path = ROOT / name
        if path.resolve() != path:
            raise ValueError(f"Unexpected link in {name}")
        contents[name] = path.read_bytes()
    if doubao:
        text = contents["SKILL.md"].decode("utf-8")
        head, sep, body = text.partition("\n---\n")
        if not sep or not head.startswith("---\n") or "\nmetadata:" in head:
            raise ValueError("Check SKILL.md front matter before adding Doubao metadata")
        contents["SKILL.md"] = (head + "\n" + DOUBAO + "---\n" + body).encode("utf-8")
    return contents


def build(doubao):
    data = files(doubao)
    sizes = [len(v) for v in data.values()]
    if len(data) > 1024 or max(sizes) > 2_000_000 or sum(sizes) > 16_000_000:
        raise ValueError("Package exceeds size or file limits")
    dest = BytesIO()
    with ZipFile(dest, "w") as z:
        for name, content in data.items():
            entry = ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, content, compress_type=ZIP_DEFLATED, compresslevel=9)
    if dest.tell() > 16_000_000:
        raise ValueError("ZIP exceeds size limit")
    return dest.getvalue()


if __name__ == "__main__":
    out = ROOT / "packages"
    out.mkdir(exist_ok=True)
    for filename, flavor in TARGETS.items():
        payload = build(flavor)
        (out / filename).write_bytes(payload)
        print(f"packages/{filename} ({len(payload)} bytes)")
