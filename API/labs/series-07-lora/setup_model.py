"""Download three pinned public files, or verify a local copy without networking."""
import argparse
import hashlib
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen

MODEL_ID = "google/bert_uncased_L-2_H-128_A-2"
REVISION = "30b0a37ccaaa32f332884b96992754e246e48c5f"
LICENSE = "Apache-2.0"
FILES = {
    "config.json": (382, "508e1f01aae55d73355cbdd82609be2f43ba5a0d3428837adbe56cf8391f8b39"),
    "vocab.txt": (231508, "07eced375cec144d27c900241f3e339478dec958f92fddbc551f295c992038a3"),
    "model.safetensors": (17739144, "7fb69ad9f6866d8983183c930e33828f326470bf6ad8bbb2ad4ed957a92e9414"),
}


def asset_path(assets=None):
    return Path(assets or os.environ.get("SIU_LORA_ASSETS") or "assets").expanduser()


def valid(path, name):
    size, expected = FILES[name]
    if not path.is_file() or path.stat().st_size != size:
        return False
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() == expected


def verify(assets=None):
    root = asset_path(assets)
    for name in FILES:
        if not valid(root / name, name):
            raise ValueError(f"Missing or changed {name}. Run python setup_model.py "
                             "in the series folder or check SIU_LORA_ASSETS.")
    return root


def download(root, name):
    """Never load code or pickle files from the model repository."""
    url = f"https://huggingface.co/{MODEL_ID}/resolve/{REVISION}/{name}"
    temporary = None
    try:
        with urlopen(url, timeout=90) as response, NamedTemporaryFile(dir=root, delete=False) as output:
            temporary = Path(output.name)
            remaining = FILES[name][0] + 1
            while remaining:
                block = response.read(min(65536, remaining))
                if not block:
                    break
                output.write(block)
                remaining -= len(block)
        if not valid(temporary, name):
            raise ValueError(f"Rejected unexpected content in {name}. Check network access and retry.")
        temporary.replace(root / name)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assets", type=Path, help="Directory for local model files (default assets).")
    parser.add_argument("--verify", action="store_true", help="Check files offline. Download nothing.")
    args = parser.parse_args()
    root = asset_path(args.assets)
    try:
        if not args.verify:
            root.mkdir(parents=True, exist_ok=True)
            for name in FILES:
                if not valid(root / name, name):
                    if (root / name).exists():
                        raise ValueError(f"Unexpected file {name}. Move it aside and retry.")
                    print("Downloading", name)
                    download(root, name)
        verify(root)
    except (ValueError, OSError) as exc:
        raise SystemExit(f"Model setup stopped. {exc}") from None
    print("Verified 3 files by SHA-256.", MODEL_ID, REVISION, LICENSE)


if __name__ == "__main__":
    main()
