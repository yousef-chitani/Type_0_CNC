# Next session
## Context (≤5 lines)
59th session settled the `Type_0_v6` X/Z motor envelope, flood-coolant bed/sump, splash tub, and spindle coolant ring (**D-396..D-400**): X & Z stay inline (`X_max = +556.2`, `Z ≈ 810–825`); EG base rebuilt with `1.8%` sloped side troughs (`Z = 122 → 110`, `19.66 L` / ~`44.2 kg`) + single rear-centre `Ø50 mm` drain `(0, 660)` matching a `18 mm` melamine + `12 mm` MDF table-saw mould; `6 mm` steel bottom plate fixed (single `Ø50` drain, `12` valid shear studs); glued 4-sided `6 mm` PC splash tub bolted directly to `YFrame` (separate under-machine drip pan dropped, D-399); and P1S-printed `KSS 80mm Coolant Ring` mounted under the JGL-80 clamp (`Z = 462.8..487.8`, `+2.9 mm` above all 14 ISO20 pull studs). `Type_0_v6`: **1487 items, 0 new errors** (**unsaved** — owner saves). Last D-number: **D-400**.

## Do this bundle: Type_0_v6 enclosure, bench/sump layout & BOM refresh
- [ ] **1. Enclosure sizing & layout:** Model the flood-coolant enclosure around the final `Type_0_v6` envelope (`X = -419.5..+556.2`, `Y = -66..+775.3`, `Z_top ≈ 825`), front doors, clear PC windows, cable/pneumatic bulkheads, and clean drainage path from the single `(0, 660)` drain through the bench top.
- [ ] **2. Bench & under-bench sump zoning:** Check/update the bench top (`6 mm` steel plate sits directly on the bench top, D-399), `Ø65` drain cutout at `(0, 660)` clearing the rear CLS apron, slide-out `600 × 400 × 250 mm` 3-stage Euro-box sump (`~30 L` working), and watertight partition from the front-left D-37 electrical cabinet.
- [ ] **3. Park-Y check & BOM refresh:** Quick check in Fusion of D-386 (`525/605`) vs D-392 (`513/578`) park Y; update `docs/bom.csv` & `docs/price-check-task-19.md` for D-397..D-400 (1× `Ø50` SS basket strainer instead of 3×, `6 mm` PC splash sheets, `G1/8"` + `3 × 1/4"` swivel/Loc-Line nozzles for the KSS ring, `18 mm` melamine + `12 mm` MDF mould stock).

## Files to load (exact paths + line ranges)
- `.claude/CODEMAP.md`
- `docs/HANDOVER.md:9-20` — 59th session summary
- `docs/decisions.md:434-442` — D-393 to D-400 (`Type_0_v6` current spec)
- `cad/v2/bench.py:16-83` — bench dimensions & D-37 cabinet zoning
- `docs/price-check-task-19.md` — ATC pneumatics & flood-coolant loop items

## Already known (don't re-investigate)
- `Type_0_v6` full-travel envelope: **X `-419.5..+556.2`** (`975.7 mm`, inline X `24HS40` + `+X` Y cable chain at `+505`), **Y `-66..+775.3`** (`841.3 mm`, spindle clamp front at `Y_min` to rear X cable chain at `Y_max`), **Z `74..~825`** (`6 mm` bottom plate `Z = 74..80`, inline Z `24HS34` & JGL-80 top hoses `Z ≈ 810–825`).
- EG base (`650 × 708.8`, `19.66 L` / ~`44.2 kg`): `1.8%` sloped side troughs `Z = 122 → 110`, flat `Z = 110` ATC well for `CY3B10-200`, single `Ø50` drain + `Ø72 × 3` recess at `(0, 660)`, aligned with `6 mm` steel bottom plate (`~26.9 kg`, `12 × M8` shear studs).
- Splash catchment: glued 4-sided `6 mm` PC tub (`X = ±319..±325`, `Y = 0..708.8`, sides `Z = 122→110..270`, rear `Z = 110..270`, front `Z = 122..190`) bolted to `YFrame` (`4 × M6` per side at `Z = 160`); separate drip pan dropped (D-399).
- Spindle coolant: P1S-printed `KSS 80mm Coolant Ring` (`Z = 462.8..487.8`, `G1/8"` inlet, `3 × 1/4"` bosses at `120°`, `+2.9 mm` above all 14 ISO20 pull studs at `Z_engage`); no Z-axis guard or lower skirt (D-400).
- On hold (do not reopen unasked): D-393 base mass, flood coolant vs D-37 cabinet, `CY3B10-200` slider in the chip well.
- Never save Fusion documents; the owner saves them. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`.

## Done when
- Enclosure & bench/sump layout decided and modelled in `Type_0_v6`, `docs/bom.csv` refreshed for D-397..D-400, decisions logged, `python tools/codemap.py --check` prints "up to date".

## Then
Hand over (`CLAUDE.md`), tick `TASKS.md`, write the next `.claude/NEXT_PROMPT.md` with the template at the bottom of `.claude/TASKS.md`.
