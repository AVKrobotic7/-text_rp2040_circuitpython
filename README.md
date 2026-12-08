# 🚀 PATRIOT (Part 1) — RP2040-Zero & OLED 128×32 Display Engine (CircuitPython)

**Author:**  (**AVKROBOTICS**)  
**Date:** March 30, 2024 | Kyiv, Ukraine  
**Platform:** Waveshare **RP2040-Zero** (Dual-Core Arm Cortex-M0+ @ 133 MHz, 264 KB SRAM, 2 MB Flash) + **OLED 128×32** (SSD1306 I2C)

---

## 📸 Electrical Schematic & Hardware Setup

| RP2040 ↔ OLED 128×32 I2C Wiring Schematic | Live OLED 128×32 Display Output |
| :---: |:---: |
| ![RP2040 OLED 128x32 Schematic](docs/rp2040_oled_schematic.png) | ![Live OLED 128x32 Display](docs/OLED.png) |

---

## 📖 Project Overview

**PATRIOT (Part 1)** is an embedded graphics and sensor-state display prototype built on the postage-stamp-sized **RP2040-Zero** board running **CircuitPython**.

The project demonstrates hardware I2C communication with a monochrome **128×32 SSD1306 OLED** display, Cyrillic/Latin bitmap font rendering (`.bdf`), Bresenham vector line drawing, rectangle primitives, and digital input state monitoring (`GP29`).

### 🎯 Demonstration Sequence
Depending on the state of digital input **`GP29`** (`output_pin.value`):
* **Active State (`GP29 == True`):**
  1. Draws an outlined rectangle (`10, 10, 60, 20`).
  2. Replaces it with a solid white filled rectangle (`60, 10, 120, 20`).
  3. Displays the Cyrillic status message **`"НЕТ ВОДЫ, СТОП"`** (*"No water, STOP"*).
  4. Progressively draws four horizontal lines (`Y = 3, 10, 17, 24`).
  5. Displays **`"ЕСТЬ ВОДА, СТАРТ"`** (*"Water present, START"*).
  6. Overlays eight vertical grid lines across the horizontal lines, then erases them step-by-step (`color=0`) before looping.
* **Idle / Alternate State (`GP29 == False`):**
  * Draws an `"X"` cross across the entire `128×32` screen, displays **`"ECTb BODA"`**, and renders a filled square.

---

## 🛠️ Hardware Specifications & Pinout

### RP2040-Zero Key Specs
* **MCU:** Raspberry Pi **RP2040** — Dual-Core Arm Cortex-M0+ up to **133 MHz**, **264 KB SRAM**, **2 MB** onboard QSPI Flash.
* **USB Interface:** **USB Type-C** for power, **UF2** drag-and-drop flashing, and low-level **PICOBOOT** protocol in `BOOTSEL` mode.

### Wiring Schematic (`RP2040-Zero` ↔ `OLED 128×32 I2C`)

| OLED 128×32 Pin | Signal | RP2040 Pin | Circuit Notes |
| :---: | :--- | :--- | :--- |
| **1** | **SDA** | **`GP8`** (`I2C0 SDA`) | External pull-up resistor **`R2 = 4.7 kΩ`** to `VCC` |
| **2** | **SCK (SCL)** | **`GP9`** (`I2C0 SCL`) | External pull-up resistor **`R1 = 4.7 kΩ`** to `VCC` |
| **3** | **VCC** | **`5V`** | Powers the OLED module's onboard 3.3 V regulator |
| **4** | **GND** | **`GND`** | Common ground reference |
| *Optional* | **RST** | **`GP10`** | Configured as `oled_reset = board.GP10` in `main.py` |
| *Sensor Input* | **Water / State In** | **`GP29`** | Digital input (`digitalio.Direction.INPUT`) switching display modes |

---

## ⚙️ Installation & CircuitPython Setup Guide

### Step 1: Install Thonny IDE
Download and install **Thonny** for your OS from [thonny.org](https://thonny.org "Thonny IDE") (or [GitHub Releases](https://github.com "Thonny Releases")).

### Step 2: Flash CircuitPython onto RP2040-Zero
1. Hold the **`BOOT` (`BOOTSEL`)** button on the RP2040-Zero, connect the **USB Type-C** cable to your PC, and release the button.
2. A new USB mass storage drive (`RPI-RP2`) will appear on your computer.
3. Download the firmware image `adafruit-circuitpython-waveshare_rp2040_zero-ru-8.2.10.uf2` from [circuitpython.org](https://circuitpython.org "CircuitPython Waveshare RP2040-Zero") and copy it onto the `RPI-RP2` drive.
4. The board will reboot automatically as a **`CIRCUITPY`** drive.
5. Open **Thonny**, go to **Run → Configure interpreter...**, and select **CircuitPython (generic)** with automatic port detection.

### Step 3: Required Libraries & Fonts (`CIRCUITPY/lib` & `CIRCUITPY/fonts`)
Copy the following Adafruit CircuitPython libraries and bitmap fonts onto the **`CIRCUITPY`** drive:

| Library / Asset | Source Repository | Destination on `CIRCUITPY` |
| :--- | :--- | :--- |
| **Bitmap Font** | [Adafruit_CircuitPython_Bitmap_Font](https://github.com "Adafruit Bitmap Font") | `/lib/adafruit_bitmap_font/` |
| **Display Text** | [Adafruit_CircuitPython_Display_Text](https://github.com "Adafruit Display Text") | `/lib/adafruit_display_text/` |
| **DisplayIO SSD1306** | [Adafruit_CircuitPython_DisplayIO_SSD1306](https://github.com "Adafruit DisplayIO SSD1306") | `/lib/adafruit_displayio_ssd1306.py` |
| **Framebuf** | [Adafruit_CircuitPython_framebuf](https://github.com "Adafruit Framebuf") | `/lib/adafruit_framebuf.py` |
| **SSD1306 Driver** | [Adafruit_CircuitPython_SSD1306](https://github.com "Adafruit SSD1306") | `/lib/adafruit_ssd1306.py` |
| **Latin & Cyrillic `.bdf` Fonts** | [Adafruit PyBadge Fonts](https://github.com "Latin BDF Fonts") & [IBM Cyrillic BDF Fonts](https://github.com "Cyrillic BDF Fonts") | `/fonts/icl8x8u.bdf` *(keep ≤ 4 `.bdf` files, ~70 KB each, to fit within the 2 MB Flash)* |

---

## 📂 Project File Architecture & Code Analysis

The RP2040 executes **`main.py`** automatically on boot. The graphics engine is split into three modular Python files:

```text
CIRCUITPY/
├── main.py             # Hardware I2C0 init, GP29 sensor polling & animation state machine
├── shape_drawer.py     # High-level wrapper for Rect, TileGrid bitmap & BDF text labels
├── line_drawer.py      # Integer Bresenham line-drawing algorithm on a 128x32 1-bit Bitmap
├── fonts/
│   └── icl8x8u.bdf     # 8x8 Cyrillic/Latin bitmap font file
└── lib/                # Adafruit displayio, SSD1306, bitmap_font & display_text modules
```

### 1. `main.py` — Hardware Initialization & Control Loop
* **Bus & Display Setup:** Releases any previous display buses (`displayio.release_displays()`), initializes hardware `busio.I2C(board.GP9, board.GP8)`, binds `I2CDisplay` at address `0x3C` with reset pin `GP10`, and instantiates `SSD1306` (`128×32`).
* **Sensor Polling:** Configures `GP29` as a digital input (`output_pin`) and branches between the full multi-step water-pump animation (`if output_pin.value:`) and the standby cross screen (`else:`).

### 2. `shape_drawer.py` — `displayio` Group Behavior
* **Single-Object Replacement (`draw_rectangle` & `draw_text`):** Each call creates a fresh `displayio.Group()`, appends a single `Rect` or `label.Label` (loaded from `fonts/icl8x8u.bdf`), and assigns it to `display.show(group)` / `display.root_group`. Consequently, drawing a new rectangle or text label automatically replaces the previous shape on screen.
* **Persistent Pixel Accumulation (`draw_line`):** Wraps a shared `128×32` 2-color `displayio.Bitmap` inside a `TileGrid`. Multiple calls to `draw_line(..., color=1)` accumulate horizontal and vertical lines on the same bitmap until explicitly erased with `color=0` or replaced by a text/rectangle group. *(See [Adafruit DisplayIO TileGrid & Group Guide](https://adafruit.com "Adafruit DisplayIO Guide") for details on `append()` vs. `insert()`).*

### 3. `line_drawer.py` — Bresenham Line Algorithm
* Implements a pure-Python integer **Bresenham line rasterizer** (`draw_line(bitmap, x0, y0, x1, y1, color)`), plotting pixels directly into the `128×32` `displayio.Bitmap` without floating-point math.

---

## 📜 License & Credits

Developed by **Oleksii Volodymyrovych Kravchenko (AVKROBOTICS)** — Kyiv, Ukraine, March 2024.
