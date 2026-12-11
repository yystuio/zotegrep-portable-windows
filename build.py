"""Build a self-contained Windows ZoteGrep bundle (no Python needed on target)."""
from __future__ import annotations

import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "_build"
SRC = BUILD / "zotegrep-src"
DIST = ROOT / "dist"
APP = DIST / "zotegrep"
ZIP = DIST / "ZoteGrep-Portable-win64.zip"
REPO = "https://github.com/marcpinet/zotegrep.git"


def run(*args: str) -> None:
    print("+", " ".join(str(a) for a in args), flush=True)
    subprocess.run([str(a) for a in args], check=True, cwd=ROOT)


def main() -> None:
    BUILD.mkdir(parents=True, exist_ok=True)
    DIST.mkdir(parents=True, exist_ok=True)

    PKG = SRC / "src" / "zotegrep"
    if not (PKG / "cli.py").exists():
        if SRC.exists():
            shutil.rmtree(SRC)
        run("git", "clone", "--depth", "1", REPO, SRC)

    static = PKG / "static"
    if not static.is_dir():
        raise SystemExit(f"missing static assets: {static}")

    if APP.exists():
        shutil.rmtree(APP)

    py = sys.executable
    run(
        py, "-m", "PyInstaller",
        "--noconfirm", "--clean", "--onedir",
        "--name", "zotegrep",
        "--distpath", DIST,
        "--workpath", BUILD / "pyinstaller",
        "--specpath", BUILD,
        "--paths", SRC / "src",
        "--add-data", f"{static};zotegrep/static",
        "--hidden-import", "uvicorn.logging",
        "--hidden-import", "uvicorn.loops.auto",
        "--hidden-import", "uvicorn.protocols.http.auto",
        "--hidden-import", "uvicorn.protocols.websockets.auto",
        "--hidden-import", "anyio._backends._asyncio",
        "--hidden-import", "pymupdf",
        ROOT / "entry.py",
    )

    if not (APP / "zotegrep.exe").exists():
        raise SystemExit("PyInstaller did not produce zotegrep.exe")

    for name in ("Start-ZoteGrep.bat", "README.md"):
        shutil.copy2(ROOT / name, APP / name)

    if ZIP.exists():
        ZIP.unlink()
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for path in sorted(APP.rglob("*")):
            if path.is_file():
                zf.write(path, path.relative_to(DIST))

    size = ZIP.stat().st_size / 1024 / 1024
    print(f"\nDone: {ZIP} ({size:.1f} MB)")


if __name__ == "__main__":
    main()
