import os
from pathlib import Path
from tempfile import NamedTemporaryFile


ASSET = Path(__file__).parent / "assets" / "catmug.jpg"
OUTPUT = Path("/output/entry.png")
OUTPUT_MODE = 0o644


def main():
    data = ASSET.read_bytes()
    if not data.startswith(b"\xff\xd8\xff"):
        raise ValueError("Asset is missing the JPEG signature")
    if len(data) > 1024 * 1024:
        raise ValueError("Asset exceeds 1 MiB")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    temp = NamedTemporaryFile(dir=OUTPUT.parent, delete=False)
    try:
        with temp:
            temp.write(data)
        os.replace(temp.name, OUTPUT)
        os.chmod(OUTPUT, OUTPUT_MODE)
    finally:
        Path(temp.name).unlink(missing_ok=True)
    print(f"Wrote {OUTPUT} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
