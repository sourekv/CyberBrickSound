#!/usr/bin/env python3
"""Puts a built engine_sets firmware beside the web page, where the page downloads it from.

    python tools/publish_firmware.py <source tree> <tag> <output folder>

The source tree is a checkout of the release tag with the firmware already built
(pio run -d <source tree>/firmware -e engine_sets). The output folder (web/firmware) gets the .bin and manifest.json with
the version, the size and the CRC-32 the page checks the download against. The tag must be v<FW_VERSION> of
firmware/include/version.h, so a published file always says the version it was released as.

.github/workflows/pages.yml runs it for the tag named in firmware/RELEASE. To try the page locally, run it with the
working tree as the source tree and serve the folder web/ over http.
"""
import datetime
import json
import pathlib
import re
import subprocess
import sys
import zlib


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    source, tag, out = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3])

    header = (source / "firmware/include/version.h").read_text(encoding="utf-8")
    found = re.search(r'^#define\s+FW_VERSION\s+"([0-9]+\.[0-9]+\.[0-9]+)"', header, re.M)
    if not found:
        sys.exit("no FW_VERSION in firmware/include/version.h")
    version = found.group(1)
    if tag != "v" + version:
        sys.exit(f"the tag {tag} does not match FW_VERSION {version}: the tag of a release is v<FW_VERSION>")

    data = (source / "firmware/.pio/build/engine_sets/firmware.bin").read_bytes()
    # the same limits as the page and the module: an ESP32-S3 image that fits the app slot
    if not (100000 <= len(data) <= 0x180000 and data[0] == 0xE9 and data[12] == 9 and data[13] == 0):
        sys.exit(f"firmware.bin ({len(data)} bytes) is not an ESP32-S3 image of a size that fits the app slot")

    def git(*args):
        return subprocess.run(["git", "-C", str(source), *args], capture_output=True, text=True, check=True).stdout.strip()

    # the same text as firmware/version.py puts into the firmware, so that the page can compare it with @info fw=
    commit = git("rev-parse", "--short=7", "HEAD")
    if git("status", "--porcelain", "--untracked-files=no"):
        commit += "-dirty"

    name = f"engine_sets-{version}-{commit}.bin"
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("engine_sets-*.bin"):
        old.unlink()
    (out / name).write_bytes(data)
    manifest = {"version": version, "git": commit, "built": datetime.date.today().isoformat(), "file": name,
                "size": len(data), "crc32": f"{zlib.crc32(data):08x}"}
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest))


if __name__ == "__main__":
    main()
