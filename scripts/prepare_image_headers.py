"""Fetch the three pinned stb headers required by src/img_util.c in a fresh checkout."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

REVISION = "5c205738c191bcb0abc65c4febfa9bd25ff35234"
HEADERS = {
    "stb_image.h": "594c2fe35d49488b4382dbfaec8f98366defca819d916ac95becf3e75f4200b3",
    "stb_image_write.h": "cbd5f0ad7a9cf4468affb36354a1d2338034f2c12473cf1a8e32053cb6914a05",
    "stb_image_resize2.h": "75eaf304de3b578f66023bd9182cfd33fb57bf2f74c86263219de0b0e02fe6b4",
}


def main():
    vendor = Path(__file__).resolve().parents[1] / "vendor"
    for name, expected in HEADERS.items():
        path = vendor / name
        if path.exists():
            if sha256(path.read_bytes()).hexdigest() != expected:
                raise SystemExit(f"Existing {name} differs from pin. Leaving it untouched.")
            continue
        with urlopen(f"https://raw.githubusercontent.com/nothings/stb/{REVISION}/{name}",
                     timeout=30) as response:
            data = response.read()
        if sha256(data).hexdigest() != expected:
            raise SystemExit(f"Unexpected content for {name}")
        with path.open("xb") as out:
            out.write(data)


if __name__ == "__main__":
    main()
