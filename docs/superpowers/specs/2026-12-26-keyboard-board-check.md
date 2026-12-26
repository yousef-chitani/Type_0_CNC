# Key board 4 x 5: check before ordering (26 Dec 2026)

**Verdict: fit to order as it is.** No fault in the board, gerbers or zip. Order 1.6 mm thick, 1 oz copper; three are needed. The points below are about building it.

| # | Found | Exact fix |
|---|---|---|
| 1 | R and C labels are on the top only, but the wires go on from below, where C1 is on the right. Easy to wire mirrored. | Optional, before ordering: in `text()` of `tools/pcb/keyboard_board.py` add a mirrored copy on `B.SilkS`, re-run. Or mark the undersides with a pen. |
| 2 | The pads joining rows between boards (RR to RL) sit under a housing rib with 1.1 mm of room. | Solder those links on the underside, trim the top flush. |
| 3 | Housing and base are drawn for a real Raspberry Pi Pico; the notes chose a DollaTek RP2040 with USB-C. Its size, holes and pins are not confirmed (Amazon blocked curl). | Buy a real Pico, or measure the DollaTek before printing the housing and cutting the base. |
| 4 | The Pico's USB face ends 3.2 mm inside the rear wall; the slot is 13 x 8 mm. | Use a cable whose plug body fits 13 x 8, or widen the slot in `v6_keyboard_parts.py`. |
| 5 | About 4 mm between the Pico and the switch pins above it. | Solder wires straight to the Pico, no pin headers. |

**Checked**
- **Rule check, run again (KiCad 10.0.4):** 0 errors, 0 unconnected, the same 80 silkscreen warnings as `drc.json` (cosmetic).
- **Nets, from the board file:** all 20 switches on the right row and column; all diodes the same way, stripe to the row, which is the firmware's `COL2ROW` [1]. No pad without a net.
- **Controller:** wired by hand, not on this board. The firmware's GP0 to GP20 are all on the Pico's edge; none is a pin it keeps for itself (GP23, 24, 25, 29) or RUN, 3V3_EN or BOOTSEL [2]. Rows and columns agree with the readme.
- **Switch and diode holes:** as Cherry's drawing [3]; a second published footprint [4] agrees, same way up. Diode hole 0.8 for a 0.55 lead [5]. No sockets: switches are soldered.
- **Housing:** openings in the STL are 14.0 at 19.05 spacing, in line with the board. Gap to the screw posts 0.20 to 0.25. No mounting holes, on purpose: the switches hold the board.
- **Gerbers and zip:** exported again, only the date lines differ; zip and folder identical. All layers and both drill files there, outline closed, 75.70 x 94.75.

| mm | JLCPCB limit [6] | Board |
|---|---|---|
| Track / gap | 0.10 / 0.10 | 0.40 / 0.40 |
| Copper ring round a plated hole | 0.18, better 0.25 | 0.30 |
| Plated / plain hole to track | 0.28 / 0.20 | 0.80 / 0.47 |
| Copper to edge | 0.20 | 0.52 |
| Drill | 0.15 to 6.3 | 0.8 to 4.0 |
| Silkscreen line | 0.15 | labels 0.15; outlines 0.12, may be faint |

**Not checked; only real parts can show it**
- Gateron's own drawing (site blocked curl): that the Milky Yellow Pro V2 fits Cherry's holes is assumed. **Cheap test:** print the top layer 1:1 on paper and push a switch through before ordering.
- JLCPCB's viewer and price. The outline may be 0.2 out [6], most of the gap to the posts: file the edge if tight.
- The firmware has never been compiled. Test every key on one board before wiring all three.

[1] github.com/qmk/qmk_firmware, docs/config_options.md · [2] datasheets.raspberrypi.com/pico/pico-datasheet.pdf, figures 2 and 3, section 2.1 · [3] cdn.sparkfun.com/datasheets/Components/Switches/MX%20Series.pdf, page 10-3 · [4] github.com/ai03-2725/MX_V2, MX-Solderable-1U · [5] vishay.com/docs/81857/1n4148.pdf, page 3 · [6] jlcpcb.com/capabilities/pcb-capabilities. Read 26 Dec 2026.
