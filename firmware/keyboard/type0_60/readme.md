# Type 0 60: keyboard for the CNC console

First QMK version (25 Dec 2026, D-479). **Never compiled and never run:** no QMK tools on the owner's PC and no board yet.

- Three `cad/pcb/keyboard-4x5` boards side by side, a Raspberry Pi Pico or a board with the same pins, two knobs.
- The knob buttons are not wired.

## Wiring (set here, nothing is soldered yet)
| Signal | Pico pin |
|---|---|
| R1 (top row) to R5 | GP0 to GP4 |
| C1 to C12, left to right (C1 to C4 of the left, middle, right board) | GP5 to GP16 |
| Feed knob A, B | GP17, GP18 |
| Spindle knob A, B | GP19, GP20 |
| Both knobs, common | GND |

## Keys
- **Green** runs the program, **yellow** pauses, **pink** stops (AXIS's own keys R, P and Esc; S resumes). They only work while AXIS has the focus: they are **not** a safety stop. The e-stop is on the control panel.
- Arrows jog X and Y, PgUp and PgDn jog Z, F1 and F2 are e-stop and machine power in AXIS.
- **The drawn legends have no Enter, Backspace, Space, Shift or Tab.** They are on Fn: Fn + Ctrl = Enter, Fn + Delete = Backspace, Fn + M = Space, Fn + Z = Shift, Fn + Q = Tab. Fn + numbers gives the Shift symbols, Fn + I and O give [ ], Fn + P gives /, Fn + . gives a comma.
- Set the console PC to the US keyboard layout.

## Build and flash
1. Set up QMK (`qmk setup`) and copy this folder to `qmk_firmware/keyboards/type0_60`.
2. `qmk compile -kb type0_60 -km default`
3. Hold BOOTSEL on the Pico, plug it in and copy the `.uf2` file onto the drive that appears. Later: hold the green key while plugging in.

## Still to do
- Compile it; then test every key, the knob direction and the steps per click (`resolution` is 4; change to 2 if one click counts as half).
- LinuxCNC must read F13 to F16 from the knobs and change the overrides. Nothing is written for that yet.
