# LinkedIn introduction post (draft, 30 Nov 2026)

Draft for the owner to edit and post. Facts are from the live `Type_0_v6` model, D-383 to D-412,
`docs/bom.csv` and `docs/phase1-schedule.md`. Nothing is built yet, so accuracy is given as a target.

## Post

I'm designing a CNC mill to build in my shed. Meet Type 0.

The goal: machine small, precise parts in aluminium, brass and steel, to a target of ±0.02 mm. The bed is sized to take mechanical keyboard cases, from 40% up to 1800 layout.

The motion system is adapted from the open PrintNC V4 platform. This is the sixth iteration, and each one taught me something about DFM and DFA. V4 relied on too many commissioned parts. V5 moved to a gantry I can make mostly from stock steel tube. V6 brings it together into a viable design:

- Cast epoxy-granite base on a steel plate, with the coolant slope and drain cast in
- Moving steel gantry, with ballscrews and closed-loop NEMA 24 steppers on every axis
- 450 × 280 mm fixture plate with an M8 grid and dowel holes
- Flood coolant, with the sump under the bench
- 2.2 kW water-cooled ATC spindle, with a 14-tool rack that slides out only for tool changes

The biggest lesson so far has little to do with CAD: write down every decision and the reason for it. I'm at over 400. When a change breaks something three systems away, the log tells me why it was that way in the first place.

Next up: ordering parts in January, with the aim of a machine moving under LinuxCNC by July 2027.

#CNC #MechanicalEngineering #LinuxCNC #PrintNC #Fusion360 #MakerProjects

## First comment

Design log, BOM and LinuxCNC config are public: https://github.com/yousef-chitani/Type_0_CNC
With thanks to the PrintNC community, and to Bootstrap Bill (Expatria Technologies) for the original inspiration.

## Images, in order (`docs/img/linkedin/`)

| File | Alt text |
|---|---|
| `2-motion-frame.png` (lead) | CAD model of a desktop CNC mill: steel moving gantry, spindle, fixture plate and a 14-tool rack behind it |
| `1-full-machine.png` | The full machine on its timber bench, with the enclosure doors open and a portrait control screen |
| `3-through-the-doors.png` | View through the front doors at the spindle, tool rack and drilled fixture plate |
| `4-spindle-and-tool-rack.png` | Close-up of the spindle with a blue coolant ring above the ISO20 tool rack |
| `5-cast-base.png` | Epoxy-granite base with splash shields, fixture plate and sliding tool rack |
| `6-electronics-backplate.png` | Electronics backplate: stepper drivers, control board, power supplies and a divided-off VFD |
