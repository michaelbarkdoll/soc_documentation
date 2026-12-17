"""Set up the practice Node.js runtime on AlmaLinux 9 only, without sudo."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen
import platform
import subprocess
import tarfile

# https://nodejs.org/dist/v24.15.0/SHASUMS256.txt
RELEASES = {
    "x86_64": ("x64", "44836872d9aec49f1e6b52a9a922872db9a2b02d235a616a5681b6a85fec8d89"),
    "aarch64": ("arm64", "73afc234d558c24919875f51c2d1ea002a2ada4ea6f83601a383869fefa64eed"),
}


def main():
    cpu = platform.machine()
    if platform.system() != "Linux" or cpu not in RELEASES:
        raise SystemExit("Use the instructions for your operating system in step 2.")
    arch, expected = RELEASES[cpu]
    base = Path.home() / "siu-s02"
    base.mkdir(exist_ok=True)
    name = "node-v24.15.0-linux-" + arch
    target = base / name
    if not target.exists():
        print("Downloading the Node.js 24.15.0 archive from nodejs.org.")
        with urlopen(f"https://nodejs.org/dist/v24.15.0/{name}.tar.gz", timeout=90) as source:
            raw = source.read()
        if sha256(raw).hexdigest() != expected:
            raise SystemExit("Checksum mismatch. Stopped before installation.")
        with TemporaryDirectory(dir=base) as temp:
            with tarfile.open(fileobj=BytesIO(raw), mode="r:gz") as archive:
                archive.extractall(temp, filter="data")
            if target.exists():
                raise SystemExit("Finish the other installation first.")
            (Path(temp) / name).rename(target)
    exe = target / "bin/node"
    if not exe.is_file() or not (target / "bin/npm").is_file():
        raise SystemExit("Incomplete Node installation. Check the folder in siu-s02.")
    version = subprocess.check_output([str(exe), "--version"], text=True).strip()
    if version != "v24.15.0":
        raise SystemExit("Found an unexpected Node version. Kept the existing files.")
    print("Ready:", version, "in ~/siu-s02")


if __name__ == "__main__":
    main()
