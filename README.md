# Type 0 CNC

A DIY 3-axis CNC mill for small, precise parts in aluminium, brass and steel. **It is in planning: nothing is built yet.**

![Type 0 V6: moving steel gantry, fixture plate and tool rack](docs/img/linkedin/2-motion-frame.png)

The current design is **V6**, adapted from the PrintNC V4 Metalcutter:

- **Base:** epoxy-granite casting on a 6 mm steel plate, with a sloped floor and one rear drain for flood coolant
- **Frame:** steel tube, moving gantry, X rails on the top and bottom of a 120 x 120 x 8 mm beam
- **Motion:** HGR20 rails on X and Y, HGR15 on Z, ballscrews and closed-loop NEMA 24 motors on every axis (two on Y)
- **Work holding:** 450 x 280 x 25 mm fixture plate, M8 grid and dowel holes
- **Spindle:** 2.2 kW ER20 water-cooled first; an ISO20 ATC spindle and a 14-tool sliding rack in Phase 2
- **Control:** LinuxCNC on a Mesa 7I76EU
- **Bench and enclosure:** 1220 x 1000 mm timber bench with the coolant sump under it; extrusion and white ACP enclosure (flood coolant and enclosure in Phase 2)

![The full machine on its bench](docs/img/linkedin/1-full-machine.png)

The renders show the Phase 2 spindle, tool rack and enclosure. The CAD is the Fusion 360 model `Type_0_v6`, which is not in this repo.

## Where to look

- [Requirements](docs/requirements.md): what the machine must do, and what is not settled
- [Decision log](docs/decisions.md): what was decided, and why (V6 starts at D-383)
- [Bill of materials](docs/bom.md) and [Phase 1 cost](docs/phase1-cost.md): confirmed prices only
- [Phase 1 schedule](docs/phase1-schedule.md): order waves and weeks (some build weeks still describe the old castings)
- [V6 bench cut list](docs/v6-bench-cutlist.md)
- [Sketches](docs/sketches): V6 sump, pneumatics, electronics backplate and enclosure, plus some older ones
- [Electrical design](docs/electrical.md): power, safety chain, 7I76EU pin map, VFD settings
- [LinuxCNC config](docs/linuxcnc.md): config files, simulator, PC set-up. **The axis limits and joints are still from an older version** (3 joints; V6 needs a second Y)
- [3D-printed parts](docs/printed-parts.md)
- [Curing heat](docs/curing-heat.md) and [epoxy options](docs/epoxy-options.md): resin choice and curing
- [Open questions](docs/open-questions.md) (many are from older versions)
- [Supplier messages](docs/supplier-messages.md): drafts
- [Handover](docs/HANDOVER.md): the latest work, for sessions

## History

Older versions, kept for reference: [V5 model](docs/v5-model.md), [V4 model](docs/v4-model.md), [v2 design notes](docs/v2-design.md), [CadQuery assembly](docs/assembly.md), [assembly in pictures](docs/assembly-steps.md), [EG moulds](docs/eg-moulds.md), [layout](docs/layout.md), [aggregates](docs/aggregates.md), [scale-down options](docs/scale-down-options.md), [I/O list](docs/io-list.md), [old bench](cad/v2/out/bench_cutlist.md).

## Credits

[PrintNC](https://wiki.printnc.info/) for the machine V6 is adapted from, and [Bootstrap Bill](https://github.com/Expatria-Technologies/bootstrap-bill-mill) for the first inspiration.
