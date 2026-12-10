

# Smart-greenhouse-monitor
IoT greenhouse climate monitoring and control system using **Raspberry Pi Pico W** and **MicroPython**.

## Team Members
- **Artem Balaniuk** ([@253208-creator](https://github.com/253208-creator)) – RGB LED status signaling (`pack/rgb_led.py`), component test scripts (`tests/`), and minor repository updates.
- **Reshat Uchak** ([@253240-hub](https://github.com/253240-hub)) – BME280 I2C sensor integration, measurement reading, and proportional smoothstep fan control logic
- **Jan Brančík** ([@270767-jpg](https://github.com/270767-jpg)) – I2C OLED UI (`leddisplay.py`), status LED driver (`rgb_led.py`), and rotary encoder interrupt handling
- **Danat Pustynnikov** ([@danat22](https://github.com/danat22)) – Hardware schematic, N MOSFET fan driver circuit (`2N7000`), breadboard wiring, prototype assembly, and component testing

## Component List
- **Microcontroller:** Raspberry Pi Pico W (RP2040);
- **Environmental Sensor:** Bosch BME280 Digital Environmental Sensor (measures atmospheric pressure, relative humidity, and temperature via **I2C**);
- **Display:** 128×64 **I2C OLED Display** (SH1106 controller, address `0x3C`);
- **Ventilation Driver:** 5V DC brushless fan driven by an **2N7000 MOSFET** and a $100\text{}\Omega$ base resistor;
- **Status Indicator:** 4-pin common-cathode **RGB LED** module (green = ventilating, red = idle);
- **User Input:** Incremental Digital Rotary Encoder (`CLK`, `DT`).

## System Block Diagram

```text
+-----------------------+       I2C0 (GP4, GP5)      +---------------------------+
|    BME280 Sensor      | -------------------------> |                           |
| (Temp, Hum, Pressure) |                            |                           |
+-----------------------+                            |                           |
                                                     |   Raspberry Pi Pico W     |
+-----------------------+      GPIO IRQ (GP17, 18)   |   (MicroPython v1.29.0)   |
|    Rotary Encoder     | -------------------------> |                           |
|   (Adjusts Tset)      |                            |  - Periodic Timer (500ms) |
+-----------------------+                            |  - Smoothstep PWM control |
                                                     |                           |
+-----------------------+       I2C0 (GP4, GP5)      |                           |
|  SH1106 OLED Display  | <------------------------- |                           |
|     (128x64 px)       |                            +-----+---------------+-----+
+-----------------------+                                  |               |
                                              PWM (GP19)   |               | GPIO (GP2, 3, 12)
                                                           v               v
                                                 +----------------+ +--------------+
                                                 |   MOSFET   | |   RGB LED    |
                                                 |    (2N7000)    | | (Green/Red)  |
                                                 +-------+--------+ +--------------+
                                                         |
                                                         v
                                                 +----------------+
                                                 |  5V DC Fan     |
                                                 +----------------+
```

## Code Diagram

<img width="1187" height="1822" alt="image" src="https://github.com/user-attachments/assets/c9ab0cc7-76a5-42e9-8a74-76004a3c6f9e" />

## Circuit Schematic & Pinout

| Component | Component Pin | Pico W Pin | Bus / Signal | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **BME280** | `VIN` / `GND` / `SCL` / `SDA` | `3V3` / `GND` / `GP5` / `GP4` | `I2C0` (400 kHz) | Environmental sensor (`0x76`) |
| **I2C OLED (SH1106)** | `VCC` / `GND` / `SCK` / `SDA` | `3V3` / `GND` / `GP5` / `GP4` | `I2C0` (400 kHz) | Shared I2C0 bus (`0x3C`) |
| **Rotary Encoder** | `+` / `GND` / `CLK` / `DT` | `3V3` / `GND` / `GP17` / `GP18` | Digital Input (`PULL_UP`) | Hardware `IRQ` for `Tset` adjustment |
| **5V Fan Driver** | Gate (via $100\text{}\Omega$ resistor) | `GP19` | `PWM` (200 Hz) | Drain to Fan `-`, Source to `GND`, Fan `+` to `5V / VBUS` |
| **RGB LED** | `-` / `R` / `G` / `B` | `GND` / `GP2` / `GP3` / `GP12` | Digital Output | Green when ventilating, Red when idle |

### Fan & N MOSFET (`2N7000`) Wiring
```text
5V (VBUS) --------> [+] 5V DC Fan [-] --------> Drain (D)    [2N7000]
                                                               |
GP19 (PWM) -------> [ 100 Ω Resistor ] --------> Gate (G)    [2N7000]  -----> [ 10k Ω Resistor ]----|
                                                               |                                    |
GND <------------------------------------------ Source (S)   [2N7000]  -----------------------------|
```

## Core Functionality & Timing
- **Environmental Monitoring (`500 ms` Timer):** A hardware `Timer(-1)` triggers `timer_handler()` every **500 ms** (`2 Hz`) to read ambient temperature (°C), relative humidity (%), and atmospheric pressure (Pa) from the BME280 sensor without blocking execution.
- **Real-Time I2C Display:** Shows live sensor readings (`T`, `H`, `P`) alongside the user-defined target temperature (`Tset`) on the 128×64 I2C OLED display.
- **Interactive Control (`GPIO IRQ`):** Hardware interrupts on `GP17` (`CLK`) and `GP18` (`DT`) (`IRQ_RISING | IRQ_FALLING`) immediately increment or decrement `Tset` by $1\text{ }^\circ\text{C}$ on every encoder detent. Also puts monitoring timer on 1 second cooldown.
- **Smoothstep PWM Ventilation & Kickstart (`200 Hz`):** Computes fan duty cycle smoothly from temperature error $e = T - T_{\text{set}}$ using $x = \text{clamp}(e / 5.0, 0, 1)$, $\text{rpm} = x^2(3 - 2x)$. When starting from standstill (`rpm == 0`) to low duty cycles (`rpm < 0.7`), `set_fan_rpm()` applies a **100 % kickstart pulse for `300 ms`**.
- **Optical Status Indication:** Whenever `rpm > 0.0`, the RGB LED switches from red to green to indicate active cooling.
- **Fault Handling:** Verifies I2C device presence at startup (`0x3C` / `0x3D` fallback) and raises descriptive diagnostic messages if wiring is disconnected.

## Five-Week Plan

| Week | Focus | Tasks & Deliverables |
| :--- | :--- | :--- |
| **Week 1** | Proposal & Setup | Define project scope, split team roles, check hardware, and set up the repo with a block diagram and pinout. |
| **Week 2** | Component Tests | Test BME280, I2C display, encoder, and 5V fan driver separately; component classes and test scripts (`tests/`). |
| **Week 3** | Integration | Connect all modules in `PROJECT.py` / `main.py` using non-blocking timer/IRQ handlers for live display and fan/LED control. |
| **Week 4** | Verification & Docs | Verify error handling, measure refresh/polling intervals, add Sphinx docs (`docs/`), and draft the poster. |
| **Week 5** | Final Demo | Finish the A3+ poster and 1–2 min demo video, finalize the README, and present the working prototype. |

## Firmware & Used Libraries

### MicroPython Version
- **Firmware:** `MicroPython v1.29.0; Raspberry Pi Pico W with RP2040`
- **IDE:** VS Code (MicroPico)

### Built-in MicroPython Libraries
- `machine` (`I2C`, `Pin`, `Timer`, `PWM`) – I2C bus communication, GPIO interrupts, 500 ms periodic hardware timer, and 200 Hz PWM fan control;
- `framebuf` – 1-bit pixel and text buffer rendering (`MONO_VLSB`) for the 128×64 I2C OLED display;
- `time` – initialization delays (`sleep_ms`) and fan startup kickstart timing (`sleep`).

### Third-Party & Custom Project Modules (`project/`)
- `pack/`
  - `__init__.py` – python module locator;
  - `config.py` – wifi settings;
  - `wifi.py` – wifi upload module;
  - `wifi_utils.py` – wifi module utilities;
  - `bme280.py` – third-party I2C driver for the Bosch BME280 temperature, humidity, and pressure sensor;
  - `led_display.py` – custom `OLED` driver class for the 128×64 I2C SH1106 display;
  - `vent.py` – custom PWM fan control module (`set_fan_rpm`) with 300 ms kickstart pulse logic;
  - `rgb_led.py` – custom `RGBLed` status indicator driver (green during ventilation, red when idle);
- `project.py` – main application entry point integrating sensors, encoder IRQ, timer loop, and actuators.

## Component Tests (Week 2 Verification)

Individual hardware verification tests performed prior to system integration (located in `tests/`):

| Component | Test Procedure | Verified Outcome |
| :--- | :--- | :--- |
| **I2C Bus & BME280** | Executed `i2c.scan()` and continuous `sensor.read_values()` output | Confirmed `0x76` (BME280) and `0x3C` (OLED) addresses and stable T/H/P readings |
| **I2C OLED (SH1106)** | Rendered test strings via `framebuf` with column offset `0x02` | Clean 128×64 text rendering without horizontal pixel shift |
| **Rotary Encoder** | Rotated clockwise/counter-clockwise with `IRQ` callback active | Accurate $\pm 1\text{ }^\circ\text{C}$ updates to `Tset` without missed steps |
| **5V Fan + 2N7000** | Tested `set_fan_rpm()` at `0%`, `35%` (with `300 ms` kickstart), and `100%` | Reliable startup at low PWM duty cycles and full stop at `0%` |
| **RGB LED** | Toggled ventilation active flag (`True` / `False`) | Green LED illuminated when ventilating (`True`); Red LED when idle (`False`) |

## Test Scripts (`tests/`)
- `tests/`
  - `test_bme280.py` – I2C bus scan (`0x76`) and BME280 temperature, humidity, and pressure readout test;
  - `test_led_display.py` – 128×64 SH1106 I2C OLED display rendering and `0x02` column offset verification;
  - `test_rgb_led.py` – common-cathode RGB LED channel and ventilation status signaling test;
  - `test_vent.py` – 5V fan PWM duty cycle and `300 ms` startup kickstart test;
  - `test_wifi.py` – Wi-Fi connection and ThingSpeak API upload verification.
 
## Video demonstration

[Download demo video here](greenhouse.mp4)

https://github.com/user-attachments/assets/d64c458c-2e20-4a76-b3f4-43fbcd3529ad

## ThingSpeak public view
https://thingspeak.mathworks.com/channels/3606634
