#!/usr/bin/env python3
"""Puts the files of the first install from the web page (docs/web-install-design.md) beside the page: the five flash
images of a built engine_sets firmware with the default sound sets, and the manifest of ESP Web Tools.

    python tools/make_web_install.py [<source tree> <output folder>]

The source tree is a checkout with everything built:
    python tools/make_default_sets.py
    pio run -d firmware -e engine_sets
    pio run -d firmware -e engine_sets -t buildfs
Without arguments: this working tree and web/firmware/install/ (not in git). .github/workflows/pages.yml runs it for
the tag named in firmware/RELEASE. To try the button locally: python -m http.server 8765 -d web, then open
http://localhost:8765 in Chrome or Edge (Web Serial works on https and localhost only).
"""
import json
import os
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PIO_HOME = pathlib.Path(os.environ.get("PLATFORMIO_CORE_DIR", pathlib.Path.home() / ".platformio"))


def main():
    if len(sys.argv) not in (1, 3):
        sys.exit(__doc__)
    source = pathlib.Path(sys.argv[1]) if len(sys.argv) == 3 else ROOT
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) == 3 else ROOT / "web/firmware/install"
    build = source / "firmware/.pio/build/engine_sets"
    # offsets: FLASH_EXTRA_IMAGES and ESP32_APP_OFFSET of PlatformIO, the data partition of firmware/partitions_sets.csv
    parts = [
        (0x0, build / "bootloader.bin"),
        (0x8000, build / "partitions.bin"),
        (0xE000, PIO_HOME / "packages/framework-arduinoespressif32/tools/partitions/boot_app0.bin"),
        (0x10000, build / "firmware.bin"),
        (0x310000, build / "littlefs.bin"),
    ]
    missing = [path.name for _, path in parts if not path.is_file()]
    if missing:
        sys.exit("missing: %s (build first, see the head of this script)" % ", ".join(missing))
    header = (source / "firmware/include/version.h").read_text(encoding="utf-8")
    version = re.search(r'^#define\s+FW_VERSION\s+"([^"]+)"', header, re.M).group(1)
    out.mkdir(parents=True, exist_ok=True)
    for _, path in parts:
        shutil.copyfile(path, out / path.name)
    manifest = {
        "name": "CB SND",
        "version": version,
        # true: the dialog asks; without it ESP Web Tools erases the whole flash, with the module's name and volume
        "new_install_prompt_erase": True,
        "new_install_improv_wait_time": 0,
        "builds": [{"chipFamily": "ESP32-S3", "parts": [{"path": p.name, "offset": o} for o, p in parts]}],
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print("install files of %s in %s" % (version, out))


if __name__ == "__main__":
    main()
