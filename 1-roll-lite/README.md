# 1-roll lite: NiceMCU-32S-DEV 2.8" display board

A single-reel dryer on the NiceMCU-32S-DEV 2.8" board (ESP32 with its own ST7789 touch screen): AHT30, four load-cell feet on one HX711, heater-outlet DS18B20, heater and blower MOSFETs on a small perfboard. No filament feeder.

- `page.html`: the page (built into `docs/1-roll-lite/` by `tools/build_site.py`): board pins, wiring, feet, firmware, build steps
- `wiring.svg`: drawn by `tools/gen_lite.py` (`python3 1-roll-lite/tools/gen_lite.py` from the repo root)
- `bom.csv`: parts list
- Firmware: `firmware/`, build `dryer-nice28` (`pio run -e dryer-nice28`); released as `dryer-nice28.bin` / `dryer-nice28-full.bin` on every `fw-v*` tag. `BOARD=nice28 sh firmware/tools/ui_sim/run.sh` renders its screens on a PC.
