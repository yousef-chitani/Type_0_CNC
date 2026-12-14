# What to apply to V6 (13 Dec 2026)

From the PrintNC wiki, the CNC course, the laser and squaring material, the UK parts list and the whole repo. Details: `docs/knowledge/`. **Nothing here is decided, and the BOM, CAD and LinuxCNC files are unchanged.**

**Checked** = looked up again in the source or recalculated after the agents reported. **Reported** = from one agent, not rechecked.

## A. Settle before the 4 January order

| # | Problem | Basis | Proposed |
|---|---|---|---|
| A1 | **V6 has no rail seats.** The rails sit straight on raw tube. `requirements.md` lists this as not settled. Tube tolerance allows about 0.9 bow over a rail; the old pass mark is 0.02. | Checked | Get the tubes first (local) and measure them. Hold the `M12` risers until seat height is known: a 3 mm seat lifts the rails by 3. Most likely epoxy, then a stretched wire to check |
| A2 | **The Z screw does not fit its mount and coupling.** LiMo: a 1204 takes BK10 and BF10. `M13` buys the 12 mm HM12-60-V for Z and `M08` a 10 x 10 coupling. The single-nut 1204 also replaced the preloaded 1605 with no decision. | Checked, except that the model was not opened | HM10-60 mount and an 8 x 10 coupling. Ask LiMo for the 1204 nut's play |
| A3 | **Safety: nothing hardwired drops the Z brake on an e-stop**, and nothing cuts the spindle if the PC or USB link dies. The safety relay went on 8 Dec; `E06` now claims a latch is enough. The VFD's factory setting is to carry on after losing contact (PC.04 = 0, PC.05 = 1). | Checked | One relay circuit for both, fed by the e-stop chain and a Mesa output; set PC.04 and PC.05. Choose the part with D-446 |
| A4 | **Rail screws `X20` are A2-70 stainless.** At HIWIN's 8.83 N·m they reach 138 % of yield (friction factor 0.2). D-134 asked for 12.9. | Checked | 12.9 (57 %). If seats are added, longer ones too |
| A5 | **Z plate is 12 mm aluminium; the stiffness check was for 20.** At 200 N, top of Z, tool movement in Y: 12 mm gives 12 to 35 µm, 15 mm 9 to 23, 20 mm 5 to 13. 12 mm steel gives 6 to 15. | Recalculated with `tools/z_plate_stiffness.py`, HGR15 rails, no riser, but the old plate outline and bolt pattern: a guide only | **Redone 14 Dec with V6's shape: 31 to 65 at 12 mm, 18 to 33 at 20 mm (`v6-part-a-checks.md`).** Try a higher support, then choose before `M12` |
| A6 | **The X roller is much softer in twist** (0.023 of the old tube). The Y roller and the bolted joints have no figure. | Reported; ratio is from our own spec | Put both in one error budget before `M17` and `M18`. Closing the X roller with a sixth metal plate may be cheap |
| A7 | **Our own rule blocks the order.** `M12`, `M17`, `M18`, `A12` wait for the assembly rehearsal, which does not exist. | Checked | Rehearse the mechanical part only; it needs no cable chain. Start from report 08, Part C |
| A8 | **X motor mount hole spacing** is 49.4, 49.5 or 50 in our sources. LiMo never answered. | Checked in the BOM | Ask LiMo again, with A2, in one message |
| A9 | **LiMo is closed 28 Jan to 14 Feb.** | Checked on their site | Ask for dispatch before 27 Jan |
| A10 | **48 V supply `E04` sits at the drivers' 48 V limit.** The wiki turns it down to 45 V. | Reported | Check that it has a trim pot before buying |
| A11 | **VFD listing contradicts itself** on RS-485 and the brake resistor. | Reported | Ask the seller before paying |
| A12 | **About £60 import VAT is missing** on the German StepperOnline parcel. With it, the all-China order is only about £22 dearer. | Reported | Add it, then compare again |
| A13 | **Spindle cable `S04`:** its type is not for moving chains, and the spindle manual says better not over 2 m (ours is 5). | Length checked; type from our own cable schedule | Do not buy it yet. Choose a chain-rated screened cable with the chain, kept as short as possible |
| A14 | **`E10` is still the old M12 sensor**, six of them. D-448 says M8 PNP-NC; V6 needs four and a spare. | Checked | Change the line |

## B. Decide before the base is cast
- **Fixings with no part or BOM line:** 8 M8 inserts for the fixture plate, 10 M4 fixings for the rack rails, 12 M8 studs, about 20 bolts from the Y frame to the bottom plate, 32 dowels. (Reported by two agents.)
- **The steel plate may bow when bonded to the casting**, and the Y rails take their flatness from it. The agent's estimate is 0.04 to 0.75 mm, on assumed values. Make a small test piece, and add vent holes in the plate.
- **Curing tent:** cardboard and a 500 W heater against roughly 540 W of loss in a 5 °C shed (estimate). D-124 asked for 50 mm insulation board. Test it empty first, with the heater clear of the cardboard.
- **Mix:** `F03` is 1-3 mm gravel, not the planned 2-5, and `F06` is garden limestone powder, not pottery grade. (Checked in the BOM.) Use the bought materials in the test bricks.
- **Coolant:** one silicone seam on a wax-cast face is the only barrier now that the drip pan is gone. Clean and test the joint on a brick.

## C. Free changes
1. **Spindle current is 6.0 A**, not "about 10 A" as in `electrical.md`: the VFD's overload protection uses it. GT settings table: report 02, F1. (Reported.)
2. **Rewrite `spindle.hal` for `hy_gt_vfd`**; it still loads `hy_vfd`. (Checked.)
3. **Add a path tolerance, such as `G64 P0.01`,** at start-up. None is set in `linuxcnc/`. (Checked.)
4. **Z needs 400 steps/mm, not 320** (4 mm lead), and the config needs 4 joints. (Checked by arithmetic.)
5. **Four-point squaring** instead of the 300 mm square; make the two X rails parallel first.
6. **Shim the ballnut flanges** with feeler stock if they do not sit flat on the rigid plates.
7. **Plan X and Y cutting at 2.5 to 3.5 m/min**, not 6, until StepperOnline gives a torque curve (first-order estimate).
8. **Grease the blocks before they go on;** paint the steel after tapping, with rail faces masked.
9. **Run the spindle in by stages** as its manual says, and set at least 1.5 L/min of water. (Reported.)

## D. Small things missing from the parts list
Threadlocker; M4, M5, M6 and M8 taps with bottoming taps, and cutting fluid; shim stock; grease; antifreeze; cutters and calipers unless owned; a probe and a connector pin for it; motor and encoder extension cables unless they come with the kit; a compressor and the minimal Phase 1 air parts (D-414). No prices were checked.

Z has **no squareness adjustment** since the tram bar went (D-430). 0.01° over 220 is 0.038 mm. Plan shims between the Z plate and the roller.

## E. Can V6 hold ±0.02?
**Not shown.** The only error budget is V3's, and it leaves out the rollers and blocks. Class C rails alone run to about 0.02. The plan relies on measuring and correcting the built machine, but the finest tool we have reads 0.01. Do one V6 error budget with A1, A5 and A6 in it, and ask LiMo the price of class H rails.

## What already passes (report 03)
Screw whip, motor inertia, rail life, Z brake and the beam's own bending.

## Not worth taking
- **A laser level.** In the thread, lines were out by 40 µm or more; a stretched wire gave about 5 µm.
- **Higher supply voltage, bigger face mills, the UK list's prices, grblHAL parts.**
- **Course formulas** without working them out again.
