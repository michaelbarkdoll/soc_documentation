"""Install one C++ runtime for n8n inside this student's home folder on AlmaLinux 9.

Run with python3.12 alma_runtime.py. This helper installs no system package.
It accepts only the named public archives with the matching SHA-256 hashes.
The .conda archive includes its own package and license information.
"""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen
from zipfile import ZipFile
import platform
import re
import sys
import tarfile

# Public metadata and download locations
# https://api.anaconda.org/release/conda-forge/libstdcxx/15.2.0
# https://pypi.org/pypi/zstandard/0.25.0/json
PACKAGES = {
    "x86_64": (
        "linux-64/libstdcxx-15.2.0-h934c35e_20.conda",
        "b5eadda8fb0df262f0d424c4a0c8c1c8d65d904ce622f07936c793ea1b8a39d9",
        "53/60/7be26e610767316c028a2cbedb9a3beabdbe33e2182c373f71a1c0b88f36/",
        "5a56ba0db2d244117ed744dfa8f6f5b366e14148e00de44723413b2f3938a902",
    ),
    "aarch64": (
        "linux-aarch64/libstdcxx-15.2.0-hef695bb_20.conda",
        "148c9c01c4fc647c98b0972397c9c51e8e83235355e22913d3acc2ee5c86a447",
        "1e/15/efef5a2f204a64bdb5571e6161d49f7ef0fffdbca953a615efbec045f60f/",
        "6dffecc361d079bb48d7caef5d673c88c8988d3d33fb74ab95b7ee6da42652ea",
    ),
}

def fetch(url, digest, place):
    target = place / Path(url).name
    if not target.exists():
        print("Downloading", target.name, flush=True)
        with urlopen(url, timeout=90) as response:
            raw = response.read(16 * 1024 * 1024)
        if sha256(raw).hexdigest() != digest:
            raise SystemExit("Download checksum mismatch. Stop and check the archive.")
        with target.open("xb") as f:
            f.write(raw)
    blob = target.read_bytes()
    if sha256(blob).hexdigest() != digest:
        raise SystemExit("Local checksum mismatch. Preserve the old copy for inspection.")
    print("Verified",target.name)
    return ZipFile(BytesIO(blob))

def main():
    cpu = platform.machine()
    if platform.system() != "Linux" or cpu not in PACKAGES or sys.version_info[:2] != (3, 12):
        raise SystemExit("Use AlmaLinux 9 x86_64 or aarch64 with Python 3.12.")
    root = Path.home() / "siu-s02" / "runtime"
    root.mkdir(parents=True,exist_ok=True)
    item, digest, wheel_dir, wheel_digest = PACKAGES[cpu]
    wheel = "zstandard-0.25.0-cp312-cp312-manylinux2014_"+cpu+".manylinux_2_17_"+cpu+".whl"
    # Open the verified wheel only for this process to read compressed files.
    with TemporaryDirectory(dir=root) as helper:
        with fetch("https://files.pythonhosted.org/packages/"+wheel_dir+wheel, wheel_digest, root) as archive:
            for name in archive.namelist():
                if name.startswith("zstandard/") and ".." not in Path(name).parts:
                    archive.extract(name,helper)
        sys.path.insert(0,helper)
        import zstandard
        with fetch("https://conda.anaconda.org/conda-forge/"+item,digest,root) as archive:
            label, = [n for n in archive.namelist() if n.startswith("pkg-") and n.endswith(".tar.zst")]
            with archive.open(label) as packed, zstandard.ZstdDecompressor().stream_reader(packed) as stream:
                with tarfile.open(fileobj=stream,mode="r|") as package:
                    for m in package:
                        if m.isfile() and re.fullmatch(r"lib/libstdc\+\+\.so\.6\.\d+\.\d+",m.name):
                            binary = package.extractfile(m).read()
                            break
                    else:
                        raise SystemExit("Expected C++ runtime is absent.")
    if b"GLIBCXX_3.4.30" not in binary:
        raise SystemExit("The downloaded runtime lacks the required symbol.")
    output = root / "lib" / "libstdc++.so.6"
    output.parent.mkdir(exist_ok=True)
    if output.exists():
        if output.read_bytes() != binary:
            raise SystemExit("A different runtime already exists. Leave that file intact.")
    else:
        with output.open("xb") as f:
            f.write(binary)
    print("Ready for n8n. Keep this folder inside ~/siu-s02/runtime/lib.")

if __name__ == "__main__":
    main()
