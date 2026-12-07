# Licences of what is in the published firmware

The web page offers the firmware as binary files (the update, `firmware-release.md`, and the first install of a new module). The firmware of
this project is **GNU GPL v3 or later** (`LICENSE` in the repository root); the source of a published version is the tag `v<version>`.

The binaries are built with PlatformIO (`espressif32@6.9.0`) and contain these components:

| Component | Used for | Licence |
|---|---|---|
| [Arduino core for ESP32](https://github.com/espressif/arduino-esp32) 2.0.17 (with its libraries BLE, LittleFS, Preferences, Update) | the framework of the firmware | LGPL 2.1 or later; some parts Apache 2.0 |
| [ESP-IDF](https://github.com/espressif/esp-idf) 4.4, with the bootloader | the system under the framework, drivers | Apache 2.0 |
| Bluetooth host stack Bluedroid (part of ESP-IDF) | the link to the page over Bluetooth | Apache 2.0 |
| [FreeRTOS](https://www.freertos.org/) (part of ESP-IDF) | tasks | MIT |
| [littlefs](https://github.com/littlefs-project/littlefs) and [esp_littlefs](https://github.com/joltwallet/esp_littlefs) | the file system of the sound sets | BSD 3-Clause; MIT |

The sounds of the default sets: `../assets/samples/LICENSE-SAMPLES.md`.
