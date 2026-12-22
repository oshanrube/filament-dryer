#!/usr/bin/env python3
"""Wiring for the 1-roll lite: the NiceMCU-32S-DEV 2.8" display board (ESP32), an AHT30, four
load-cell feet on one HX711, a heater-outlet DS18B20, and the heater and fan drivers.

Writes 1-roll-lite/wiring.svg and images/board-connectors.svg.  Run from the repo root:
    python3 1-roll-lite/tools/gen_lite.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT.parent / "1-roll-v2" / "tools"))
from gen_v2 import D, RED, BLACK, ORANGE, YELLOW, BLUE, GREY, GREEN, PURPLE, BROWN, TEAL, PINK, WHITE_W  # noqa: E402


def schematic():
    d = D(1600, 1150)
    d.text(30, 36, "1-roll lite: wiring, NiceMCU-32S-DEV 2.8\" display board", "t")
    d.text(30, 58, "The board has its own screen and touch. Everything below plugs into its connectors (names as printed on the board). "
                   "Crossing wires are not joined unless a dot is shown.", "v")
    TOP = 110

    # 12 V in
    d.box(30, 80, 120, 60, "J1 XT60 12 V in", "shared supply")
    d.wire([(150, TOP), (190, TOP)], RED, 4)
    d.o.append(f'<rect x="190" y="{TOP - 9}" width="46" height="18" rx="3" fill="#fff" stroke="#111" stroke-width="1.4"/>')
    d.text(213, TOP - 16, "F1 20 A", "p", "middle")
    d.wire([(236, TOP), (1560, TOP)], RED, 3)
    d.text(1560, TOP - 10, "+12 V", "v", "end")
    d.wire([(150, 130), (170, 130), (170, 150)], BLACK, 4); d.gnd(170, 150)

    # MP1584 -> VIN on the UART connector
    d.box(255, 170, 130, 110, "U2 MP1584", "set to 5.0 V first")
    d.wire([(255, TOP), (255, 230)], RED, 2); d.dot(255, TOP, RED)
    d.wire([(255, 255), (215, 255), (215, 300)], BLACK, 2); d.gnd(215, 300)
    d.term(255, 230, "IN+"); d.term(255, 255, "IN−")
    d.term(385, 230, "OUT+", "end"); d.term(385, 255, "OUT−", "end")

    # the board
    UX, UY, UW, UH = 470, 170, 420, 540
    d.o.append(f'<rect class="mod" x="{UX}" y="{UY}" width="{UW}" height="{UH}" rx="6"/>')
    d.text(UX + UW / 2, UY + 22, "U1 NiceMCU-32S-DEV 2.8\" (ESP32, XH-32S)", "r", "middle")
    d.text(UX + UW / 2, UY + 40, "own ST7789 screen + CST816D touch; USB-C for flashing", "p", "middle")
    RX = UX + UW
    d.wire([(385, 230), (470, 230)], ORANGE, 2); d.text(428, 222, "5 V", "p", "middle")
    d.wire([(385, 255), (470, 255)], BLACK, 2)
    d.dot(408, 255, BLACK); d.wire([(408, 255), (408, 300)], BLACK, 2); d.gnd(408, 300)
    d.term(470, 230, "UART: VIN"); d.term(470, 255, "UART: GND")
    d.text(UX + 18, 282, "(UART TX/RX: leave free, USB serial)", "p")

    # AHT30 on the I2C connector (left side)
    for y, lab in ((360, "I2C: 3V3"), (385, "I2C: IO21 (SDA)"), (410, "I2C: IO22 (SCL)"), (435, "I2C: GND")):
        d.term(470, y, lab)
    d.o.append('<rect class="bx" x="110" y="340" width="270" height="120" rx="6"/>')
    d.text(205, 382, "P1 AHT30 probe", "r", "middle")
    d.text(205, 400, "chamber air, I2C 0x38", "p", "middle")
    d.text(205, 416, "plugs straight in", "p", "middle")
    for y, col, lab in ((360, ORANGE, "VCC"), (385, GREEN, "SDA"), (410, BLUE, "SCL"), (435, BLACK, "GND")):
        d.wire([(380, y), (470, y)], col, 2)
        d.term(380, y, lab, "end")

    # bottom pins: I/O (IO39) and SPI (IO18) for the HX711
    for x, lab in ((520, "I/O: 3V3"), (580, "I/O: IO39"), (640, "I/O: GND"), (730, "SPI: IO18")):
        d.o.append(f'<circle cx="{x}" cy="{UY + UH}" r="5" fill="#fff" stroke="#111" stroke-width="1.4"/>')
        d.o.append(f'<text class="p" x="{x + 4}" y="{UY + UH - 10}" transform="rotate(-90 {x + 4} {UY + UH - 10})">{lab}</text>')
    d.text(800, 560, "on the board, not wired:", "p", "middle")
    d.text(800, 576, "IO35 (spare, input only),", "p", "middle")
    d.text(800, 592, "SD card (shares IO18/19/23:", "p", "middle")
    d.text(800, 608, "leave the slot empty),", "p", "middle")
    d.text(800, 624, "RGB LED IO4/16/17 = status", "p", "middle")

    # HX711 below, the four feet into it in parallel
    HY = 800
    d.o.append(f'<rect class="mod" x="470" y="{HY}" width="300" height="120" rx="6"/>')
    d.text(620, HY + 92, "U3 HX711 (channel A)", "r", "middle")
    d.text(620, HY + 108, "VCC 3V3: E+ about 3 V", "p", "middle")
    for x, lab, col in ((520, "VCC", ORANGE), (580, "DT", PINK), (640, "GND", BLACK), (730, "SCK", TEAL)):
        d.wire([(x, UY + UH), (x, HY)], col, 2)
        d.pin_top(x, HY, lab)
    # junction of the four cells
    JX = 200
    for i, (lab, col) in enumerate((("E+ (all red)", RED), ("E− (all black)", BLACK), ("A− (all white)", WHITE_W), ("A+ (all green)", GREEN))):
        y = HY + 25 + i * 22
        d.wire([(JX + 120, y), (470, y)], col, 2.4)
        d.term(470, y, ["E+", "E−", "A−", "A+"][i])
        d.text(JX + 128, y - 4, lab, "p")
    d.o.append(f'<rect class="bx" x="{JX}" y="{HY + 5}" width="120" height="100" rx="6"/>')
    d.text(JX + 60, HY + 50, "J7 junction", "r", "middle")
    d.text(JX + 60, HY + 68, "4 cells in parallel", "p", "middle")
    for i in range(4):
        y = HY - 30 + i * 52
        d.box(30, y, 110, 42, f"LC{i + 1}", ["front-left", "front-right", "back-left", "back-right"][i] + " foot")
        d.wire([(140, y + 21), (JX, y + 21 if HY + 5 <= y + 21 <= HY + 105 else min(max(y + 21, HY + 12), HY + 98))], GREY, 5)
    d.text(30, HY + 190, "Each foot: a K1C bed strain gauge, 4 wires", "p")

    # right side: fan, heater, DS18B20
    for y, lab in ((260, "SPI: IO23 (MOSI) fan"), (520, "SPI: IO27 (CS) heater"), (640, "SPI: IO19 (MISO) 1-wire")):
        d.term(RX, y, lab, "end")
    # fan: Q2 IRLZ44N
    BX = 1030
    d.wire([(BX, TOP), (BX, 150)], RED, 3); d.dot(BX, TOP, RED)
    d.box(BX - 50, 150, 100, 50, "blower", "5015 12 V")
    d.wire([(BX, 200), (BX, 230)], BLACK, 3)
    d.dot(BX, 130, RED); d.wire([(BX, 130), (BX + 80, 130)], RED, 2)
    d.diode_v(BX + 80, 130, 215, "D1 1N5819")
    d.wire([(BX + 80, 215), (BX, 215)], BLACK, 2); d.dot(BX, 215, BLACK)
    d.box(BX - 25, 230, 50, 60, "Q2", "")
    d.text(BX + 32, 270, "IRLZ44N", "p")
    d.wire([(BX, 290), (BX, 300)], BLACK, 2); d.gnd(BX, 300)
    d.wire([(RX, 260), (RX + 18, 260)], GREEN, 2); d.res_h(RX + 18, RX + 68, 260, "R4 100 Ω", GREEN)
    d.wire([(RX + 68, 260), (BX - 25, 260)], GREEN, 2)
    d.dot(RX + 82, 260, GREEN); d.res_v(RX + 82, 260, 335, "R5 10k", GREEN, right=False); d.gnd(RX + 82, 335)
    # heater: PC817 -> IRF3205
    PX = 1150
    d.wire([(RX, 520), (1040, 520), (1040, 580), (1060, 580)], PURPLE, 2)
    d.res_h(1060, PX, 580, "R1 470 Ω", PURPLE)
    d.box(PX, 545, 100, 110, "OK1 PC817", "")
    d.term(PX, 580, "1"); d.term(PX, 620, "2")
    d.wire([(PX, 620), (PX - 25, 620), (PX - 25, 645)], BLACK, 2); d.gnd(PX - 25, 645)
    d.term(PX + 100, 580, "4", "end"); d.term(PX + 100, 620, "3", "end")
    d.wire([(PX + 100, 580), (PX + 130, 580)], RED, 2)
    d.res_v(PX + 130, 580, TOP, "R2 1 kΩ", RED, right=False); d.dot(PX + 130, TOP, RED)
    d.wire([(PX + 100, 620), (PX + 190, 620), (PX + 190, 520), (PX + 240, 520)], YELLOW, 2)
    d.dot(PX + 155, 620, YELLOW); d.res_v(PX + 155, 620, 700, "R3 10k", YELLOW, right=False); d.gnd(PX + 155, 700)
    HX = 1420
    d.wire([(HX, TOP), (HX, 150)], RED, 4); d.dot(HX, TOP, RED)
    d.box(HX - 65, 150, 130, 46, "TS1 KSD301", "85 °C, 16 A", "safe")
    d.wire([(HX, 196), (HX, 216)], RED, 4)
    d.box(HX - 65, 216, 130, 46, "TF1 thermal fuse", "92 °C, 15 A", "safe")
    d.wire([(HX, 262), (HX, 300)], RED, 4)
    d.box(HX - 60, 300, 120, 64, "H1 PTC heater", "12 V 150 W")
    d.wire([(HX, 364), (HX, 480)], BROWN, 4)
    d.text(HX + 8, 410, "heater −", "p"); d.text(HX + 8, 426, "14 AWG", "p")
    d.box(HX - 30, 480, 60, 80, "Q1", "")
    d.text(HX, 528, "IRF3205", "p", "middle")
    d.text(HX - 38, 512, "G", "p", "end")
    d.wire([(HX, 560), (HX, 620)], BLACK, 4); d.gnd(HX, 620)
    d.text(HX + 14, 640, "14 AWG back to J1", "p"); d.text(HX + 14, 656, "Q1: 25 mm heatsink", "p")
    # DS18B20 on IO19
    DSX = 960
    d.wire([(RX, 640), (DSX, 640), (DSX, 800)], PURPLE, 2)
    d.dot(DSX, 700, PURPLE); d.res_h(DSX, DSX + 46, 700, "", PURPLE); d.flag(DSX + 46, 700, "3V3", ORANGE)
    d.text(DSX + 23, 722, "R6 4.7k", "p", "middle")
    d.plain(912, 800, 96, 90, [("P2 DS18B20", "r"), ("heater outlet", "p")])
    d.pin_top(DSX, 800, "DQ")
    d.flag_down(932, 890, "3V3"); d.wire([(990, 890), (990, 900)], BLACK, 2); d.gnd(990, 900)

    notes = [
        "Grounds: the SPI connector has no ground pin. The driver board's ground comes from the UART connector's GND (the MP1584's OUT−), "
        "and everything meets at J1's black wire. 3V3 for the probes and the HX711 comes from the board's I2C and I/O connectors.",
        "Heater path (thick lines): 150 W at 12 V is about 12.5 A: 20 A fuse, 14 AWG soldered straight to Q1's legs, KSD301 16 A, thermal fuse 15 A. "
        "Q1's gate is driven from 12 V through the PC817; R3 holds it off while the ESP32 boots.",
        "Four feet in parallel: every red to E+, every black to E−, every white to A−, every green to A+. Press each foot: all must push the reading the "
        "same way, or swap that foot's white and green. One calibration works because the reel always sits in the same place.",
        "The DS18B20 is required: the firmware won't heat without a heater-outlet reading. Leave the SD slot empty: it shares IO18, IO19 and IO23.",
    ]
    for i, n in enumerate(notes):
        d.text(30, 1060 + i * 19, n, "v")
    d.save(ROOT / "wiring.svg", "1-roll lite wiring")


if __name__ == "__main__":
    schematic()
