# LinkedIn introduction post (draft, 30 Nov 2026)

Draft for the owner to edit and post. Facts are from the live `Type_0_v6` model, D-383 to D-412,
`docs/bom.csv` and `docs/phase1-schedule.md`. Nothing is built yet, so accuracy is given as a target.

## Post

I'm designing a CNC mill to build in my shed. Meet Type 0.

The goal: machine small, precise parts in aluminium, brass and steel, to a target of ±0.02 mm. The bed is sized to take mechanical keyboard cases, from 40% up to 1800 layout.

The motion system is adapted from the open PrintNC V4 Metalcutter. This is the sixth version of the design, and every version taught me what to drop. V4 relied on too many commissioned parts. V5 moved to a gantry I can make mostly from stock steel tube. V6 turns it into a complete machine:

🔹 Cast epoxy-granite base on a steel plate, with the coolant slope and drain cast in
🔹 Moving steel gantry, ballscrews on every axis, closed-loop NEMA 24 steppers
🔹 450 × 280 mm fixture plate with an M8 grid and dowel holes
🔹 Flood coolant, with the sump under the bench (Phase 2)
🔹 2.2 kW water-cooled spindle to start, then an ATC spindle with a 14-tool rack that slides out only for tool changes (also Phase 2; the renders show the finished machine)
🔹 LinuxCNC on a Mesa 7I76EU, with electronics split into three zones to keep VFD noise away from the signals
🔹 A bench and enclosure in a 1220 × 1000 mm footprint (enclosure in Phase 2)

The biggest lesson so far has little to do with CAD. I write down every decision and the reason for it. I'm at 412. When a change breaks something three systems away, that log tells me why it was that way in the first place.

Nothing is cut yet. The first orders are planned for January 2027, and I'm aiming for a machine moving under LinuxCNC by July.

If you've cast epoxy granite or built a PrintNC: what would you check before pouring?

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
