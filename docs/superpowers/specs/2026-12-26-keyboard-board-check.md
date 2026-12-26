# Key board 4 x 5: check before ordering (26 Dec 2026)

**Verdict: fit to order as it is.** No fault in the board, gerbers or zip. Order 1.6 mm thick, 1 oz copper; three are needed. The points below are about building it, not the board, except the optional first one.

| # | Found | Exact fix |
|---|---|---|
| 1 | R and C labels are on the top only. The switches and housing cover them, and the wires go on from below, where C1 is on the right. Easy to wire mirrored. | Optional, before ordering: in `text()` of `tools/pcb/keyboard_board.py` add a mirrored copy on `B.SilkS`, then re-run. Or mark the undersides with a pen. |
| 2 | The pads that join the rows between boards (RR to RL) sit under a housing rib with 1.1 mm of room. | Solder those links on the underside and trim the top flush. |
| 3 | The housing and base are drawn for a real Raspberry Pi Pico, but the notes chose a DollaTek RP2040 with USB-C (`docs/handover-archive.md`). Its size, holes and pins are not confirmed (Amazon blocked curl). | Buy a real Pico, or measure the DollaTek before printing the housing and cutting the base. Does not touch this board. |
| 4 | The Pico's USB face ends 3.2 mm inside the rear wall; the slot is 13 x 8 mm. | Use a cable whose plug body fits 13 x 8, or widen the slot in `v6_keyboard_parts.py`. |
| 5 | About 4 mm between the Pico and the switch pins above it. | Solder wires straight to the Pico, no pin headers. Fit the diodes before the switches. |

## What was checked
- **Rule check (KiCad 10.0.4, run again):** 0 errors, 0 unconnected, the same 80 warnings as `drc.json`, all silkscreen lines crossing. Cosmetic.
- **Nets, from the board file:** all 20 switches reach the right row and column. All 20 diodes face the same way, stripe to the row. That is QMK's `COL2ROW` [1], as set in `keyboard.json`. No pad without a net.
- **Controller:** it is not on this board; it is wired by hand. The firmware uses GP0 to GP20. All are on the Pico's edge, and none is one it keeps for itself (GP23, 24, 25, 29) or its RUN, 3V3_EN or BOOTSEL line [2]. R1 to R5 and C1 to C12 agree between board, firmware and readme.
- **Switch holes:** 4.0, 1.7 and 1.5 mm at the positions on Cherry's drawing [3]. A second published footprint [4] has the same positions and the same way up. Spacing 19.05. No sockets: switches are soldered.
- **Diode:** 0.8 hole for a 0.55 lead [5]; the body clears the switch base.
- **Housing:** key openings measured in the STL are 14.0 mm at 19.05 and line up with the board. Board top is 5.0 below the plate top, as Cherry asks. Gap to the screw posts 0.20 to 0.25. No mounting holes, on purpose: the switches hold it.
- **Gerbers and zip:** exported again; the only differences are the date lines. Zip and folder are identical. Both copper, mask and silkscreen layers, outline and two drill files (94 plated, 60 plain holes) are there. Outline closed, 75.70 x 94.75.

| JLCPCB limit [6] | Limit | Board |
|---|---|---|
| Track / gap | 0.10 / 0.10 | 0.40 / 0.40 |
| Copper ring round a plated hole | 0.18, better 0.25 | 0.30 |
| Plated / plain hole to track | 0.28 / 0.20 | 0.80 / 0.45 |
| Copper to edge | 0.20 | 0.52 |
| Drill | 0.15 to 6.3 | 0.8 to 4.0 |
| Silkscreen line | 0.15 | labels 0.15; outlines 0.12, may print faint |

## Not checked: only real parts can show it
- Gateron's own drawing (site blocked curl): that the Milky Yellow Pro V2 fits Cherry's holes is assumed. **Cheap test:** print the top layer 1:1 on paper and push a switch through before ordering.
- JLCPCB's own viewer and price. The outline can be 0.2 mm out [6], which uses most of the 0.20 to 0.25 gap; file the board edge if tight.
- The firmware has never been compiled. Test each key on one board before wiring all three.

[1] raw.githubusercontent.com/qmk/qmk_firmware/master/docs/config_options.md · [2] datasheets.raspberrypi.com/pico/pico-datasheet.pdf, figures 2, 3 and section 2.1 · [3] cdn.sparkfun.com/datasheets/Components/Switches/MX%20Series.pdf, pages 10-2 and 10-3 · [4] github.com/ai03-2725/MX_V2, MX-Solderable-1U · [5] vishay.com/docs/81857/1n4148.pdf, page 3 · [6] jlcpcb.com/capabilities/pcb-capabilities. All read 26 Dec 2026.
