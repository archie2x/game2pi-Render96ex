#!/usr/bin/env python3
"""Stage the built game with Render96's model and HD texture packs in build/stage.

Run tools/build.py first. The packs are downloaded once to build/downloads
(checksums pinned) and extracted to build/packs. build/stage then holds the
game folder's contents: the executable, res/ (assets plus HD textures) and
dynos/ (model packs), and DynOS.config.txt, which turns every model pack on.
"""
import hashlib
from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "source/build/us_pc"
CACHE = ROOT / "build/downloads"
PACKS = ROOT / "build/packs"
STAGE = ROOT / "build/stage"
EXECUTABLE = "sm64.us.f3dex2e"
# Each archive holds one or more top-level directories whose contents go to the destination.
ARCHIVES = (
    ("models", "dynos/packs", False,
     "https://github.com/Render96/ModelPack/releases/download/3.25/Render96_DynOs_v3.25.7z",
     "22eea6dafcc0a87659d60513eb6a6b0f4ea0acbc6645a6b1b445de9e5812e6df"),
    ("textures", "res/gfx", True,
     "https://github.com/pokeheadroom/RENDER96-HD-TEXTURE-PACK/releases/download/1.3.26.7.7/"
     "Render96.HD.Texture.Pack.1.3.26.7.7.7z",
     "a9ea999c8a4a2bd68954b0f9eecee62db481ef31f6189cf362cc72c9edc4191c"),
)

def run(*command, **kwargs):
    print("Running:", " ".join(map(str, command)), flush=True)
    return subprocess.run([str(part) for part in command], check=True, **kwargs)


def sha256(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


if not (OUTPUT / EXECUTABLE).exists():
    raise SystemExit("Run tools/build.py first")
if not shutil.which("7zz"):
    raise SystemExit("7-Zip is required: brew install sevenzip")
CACHE.mkdir(parents=True, exist_ok=True)
shutil.rmtree(STAGE, ignore_errors=True)
game = STAGE
game.mkdir(parents=True)
run("rsync", "-a", OUTPUT / EXECUTABLE, OUTPUT / "res", OUTPUT / "dynos", game)
for name, destination, flatten, url, checksum in ARCHIVES:
    archive = CACHE / url.rsplit("/", 1)[1]
    if not archive.exists():
        partial = archive.with_suffix(".partial")
        run("curl", "-L", "--fail", "--retry", "2", "--output", partial, url)
        partial.replace(archive)
    if sha256(archive) != checksum:
        raise SystemExit("Checksum mismatch: " + archive.name)
    extracted = PACKS / name
    if not (extracted / ".complete").exists():
        shutil.rmtree(extracted, ignore_errors=True)
        extracted.mkdir(parents=True)
        run("7zz", "x", "-bso0", f"-o{extracted}", archive)
        (extracted / ".complete").touch()
    target = game / destination
    target.mkdir(parents=True, exist_ok=True)
    for directory in sorted(path for path in extracted.iterdir() if path.is_dir()):
        # Model packs keep their directory names; texture files overlay res/gfx.
        run("rsync", "-a", f"{directory}/" if flatten else directory, target)


def pack_option(name):
    """DynOS's configuration key for a model pack directory (data/dynos_opt.cpp)."""
    value = 5381
    for byte in name.encode():
        value = (value * 33 + byte) & 0xFFFFFFFF
    return f"dynos_pack_{value:08X}"


# Packs are off by default. This seeds a first-run DynOS configuration enabling them.
defaults = STAGE / "DynOS.config.txt"
defaults.write_text("".join(pack_option(path.name) + "=1\n"
                            for path in sorted((game / "dynos/packs").iterdir()) if path.is_dir()))

head = subprocess.check_output(["git", "-C", ROOT / "source", "rev-parse", "HEAD"], text=True).strip()
(STAGE / "SOURCE.txt").write_text(f"https://github.com/archie2x-upstream/Render96ex\ngame2pi {head}\n")
print("Staged:", STAGE)
