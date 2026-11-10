"""Build and validate a package without publishing anything.

Run from the project root. Set --module to the package's import name.
Use --dist-dir to validate existing artifacts instead of rebuilding them.
"""

import argparse
import os
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path


def run(*args: str, cwd: Path | None = None) -> None:
    subprocess.run(args, check=True, cwd=cwd)


def check(dist: Path, module: str, work: Path) -> None:
    wheels = list(dist.glob("*.whl"))
    sdists = list(dist.glob("*.tar.gz"))
    if len(wheels) != 1 or len(sdists) != 1:
        raise SystemExit("Expected exactly one wheel and one .tar.gz sdist.")
    artifacts = [wheels[0].resolve(), sdists[0].resolve()]
    run("uv", "run", "--locked", "twine", "check", "--strict", *map(str, artifacts))
    for index, artifact in enumerate(artifacts):
        print(f"\nContents of {artifact.name}:", flush=True)
        if artifact.suffix == ".whl":
            with zipfile.ZipFile(artifact) as archive:
                print("\n".join(archive.namelist()), flush=True)
        else:
            with tarfile.open(artifact) as archive:
                print("\n".join(archive.getnames()), flush=True)
        env = work / f"install-{index}"
        run("uv", "venv", "--python", sys.executable, str(env))
        python = env / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        run("uv", "pip", "install", "--python", str(python), str(artifact))
        # Isolated mode and a temporary cwd prevent imports from the checkout.
        run(
            str(python),
            "-I",
            "-c",
            f"import importlib; importlib.import_module({module!r})",
            cwd=work,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--module", default="my_project")
    parser.add_argument("--dist-dir", type=Path)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="release-check-") as directory:
        work = Path(directory)
        dist = args.dist_dir.resolve() if args.dist_dir else work / "dist"
        if args.dist_dir is None:
            run("uv", "build", "--no-sources", "--out-dir", str(dist))
        check(dist, args.module, work)


if __name__ == "__main__":
    main()
