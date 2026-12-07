# Releasing the firmware for the web page

Status: 2026-11-29: built and tried on the real module. Version 0.2.0 is the first released one: it was written into
the module from a file over Bluetooth, released, and then, from a module put back to `0.1.0+444278e`, the page downloaded
it and wrote it over Bluetooth (1.05 MB in 1 min 7 s); the module restarted and reports `0.2.0+bca53e2`. The silence
after power-up, the engine and the horn of 0.2.0 were confirmed the same day, after the release. Version 0.2.1 (reading
over Bluetooth) was released the same day, after the owner had tried the clean build `0.2.1+0574263` on the module.
Version 0.2.2 (the spoken PIN, `ble-link.md`) was released on 2026-12-04: the code was tried on the module by microphone
recordings; of the clean build `0.2.2+8a983af` only the start and the reported version were checked before the tag.
Version 0.2.3 (the Bluetooth name: own name or `CB SND` plus the end of the address, the page's box Module with Default) was released on 2026-12-06 after the owner had tried the build on a module.

The web page offers the last three released versions for download, the current one preselected (0.2.0 was removed from the page on 2026-12-07). The user connects, sees the version on the module and
the published one in the box **Firmware**, presses **Update to ...** and confirms; the page downloads the file, checks its
size and CRC and sends it over the link in use (`ble-link.md`, "Firmware update over the link"). Nothing is saved on the
computer and nothing is written without the question. With the same version on the module the button reads **Write ...
again**. **From a file...** writes a file the user chooses.

## Why a release is a separate step

A module whose new firmware does not start does not return to the old one and can only be fixed over USB. Therefore a
change on `main` publishes no firmware: only the tags listed in `firmware/RELEASE` are built, and a version goes there only
after it has been tried on the module.

## How to release a version

The tag `v0.1.0` marks an early state that was not tried; the first version released for the page would be `0.2.0`.

1. Raise `FW_VERSION` in `firmware/include/version.h` and commit.
2. Build it (`pio run -d firmware -e engine_sets`), write it to the module and try it.
3. Tag that commit and push both:

   ```
   git tag -a v0.2.0 -m "Firmware 0.2.0: what is new, what was tried"
   git push origin main v0.2.0
   ```

4. Add a line with the tag and a short note for the page as the **first** line of `firmware/RELEASE` (the earlier versions stay
   below and can be chosen on the page). **At most three versions:** remove the oldest line in the same commit; its tag stays and its
   history is in this document. Commit and push.
5. Watch GitHub, Actions, "Pages". Then connect from the page: it should show the new version.
   After the first release, try the download into the module once with a USB cable at hand.

To withdraw a version, remove its line from `firmware/RELEASE` and push. Keep there only versions that can update a module again
over the link.

## What happens on GitHub

`.github/workflows/pages.yml` reads the tags, builds `engine_sets` of each tagged source and runs `tools/publish_firmware.py`, which puts into
`web/firmware/` the files `engine_sets-<version>-<commit>.bin` and `manifest.json` (of the current version: version, commit, build
date, file name, size, CRC-32 and note; the same of the others in the list `older`). The folder `web/` is then deployed as before.
The same job then builds the default sets and the data partition of the tag and puts the files of the first install (of the first line only) into
`web/firmware/install/` (`tools/make_web_install.py`; the box **New module** of the page, `web-install-design.md`).
The tag must be `v<FW_VERSION>` of the tagged source, otherwise the job fails. If anything fails, nothing is deployed
and the published page stays as it was.

The published file is built by GitHub from the tag; it is not byte for byte the file that was tried. The source and the
platform (`espressif32@6.9.0`, PlatformIO 6.2.0) are the same, the build date differs. It is built again at every
deployment of the page, so the build date (and with it the CRC) can change while the version stays.

A tag cannot deploy the page by itself: the environment `github-pages` accepts deployments from `main` only. That is why
the choice is a file on `main`.

## The page

It reads `manifest.json` in the folder `firmware/` beside itself after connecting; a page opened from the disk reads it from
`https://sourekv.github.io/CyberBrickSound/` (GitHub Pages allows that; tried from a `file://` page in headless Edge). Without
internet or without a released version it says so and offers only the file chooser. So after connecting the page makes a
request to GitHub, also when nothing is updated.

## Trying the page locally

```
pio run -d firmware -e engine_sets
python tools/publish_firmware.py . v0.1.0 web/firmware
python -m http.server 8765 --directory web
```

The tag in the second line is `v<FW_VERSION>` of the working tree. Open `http://localhost:8765/` and use the simulated
module. Delete `web/firmware/` afterwards (it is ignored by git).
