# V6 Mod X-Roller Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Model the 5 plates and their fasteners of the V6 Mod X-Roller in the Fusion design `Type_0_v6_Mod_X_Roller`, and prove them with DFM, DFA and clash checks over the full X travel.

**Architecture:** One plain-Python data module holds every plate, hole and fastener in world mm. It has a `--check` mode for edge distances, hole-to-hole gaps, blind-tap clearance and the stiffness report, and it runs without Fusion. The next bundle's edge jigs reuse it. A Fusion build script execs the module and makes the bodies. A separate read-only Fusion check script gates the result.

**Tech Stack:** Python 3 (no deps) for the data module; Fusion 360 API through `fusion_mcp_execute` for build and check.

**Spec:** `docs/superpowers/specs/2026-12-10-mod-x-roller-design.md` (D-429, D-430).

## Global Constraints
- World coordinates = `Type_0_v6`, mm (the Fusion API is in cm: divide by 10).
- Envelope: X −317.5..−152.5, Y 548.5..676.5, Z 460..540. Nothing new outside the old parts' extremes (X −322.5..−137.5).
- Face-only plates for the JLCCNC Special Deal: no threads (`Threads = None`, D-424). Tapped holes are tap-drill holes (M6 Ø5.0, M5 Ø4.2, M4 Ø3.3). Edge holes are drilled by the owner through PETG jigs (D-426, D-428 method). Every face feature is cut from one face per plate.
- No unmillable internal corners: every closed internal vertical corner R ≥ 4.
- Blind tapped holes: hole depth ≥ engagement + 2.7.
- Fusion: never save documents; never touch `Type_0_v6_Mod_Y_Roller` or `Type_0_v6`. Hide replaced parts, never delete them.
- Real geometry only: every mating value below was measured in `Type_0_v6_Mod_X_Roller` (76th–77th sessions).

## Builder decisions (pinned; recorded in the spec)
| Plate | Box (X; Y; Z) | Features |
|---|---|---|
| `Floor` | −307.5..−162.5; 548.5..666.5; 460..475 | Front rebate Y 548.5..558.5, Z 465..475 (open both ends: the front wall sits on the 5 mm lip). 8× Ø6.5 through at X {−297.5, −257.5, −212.5, −172.5} × Y {590, 643} (plain, as D-425). Trough Y 600.5..632.5, Z 470..475, X −247.5..−162.5 (open at +X, R4 vertical corners at −X). Edge: ±X faces 2× Ø4.2 × 16.5 at Y {570, 660}, Z 467.5; back face (Y 666.5) 2× Ø3.3 × 13.5 at X {−260, −220}, Z 467.5. |
| `Front_Wall` | −307.5..−162.5; 548.5..558.5; 465..540 | 6× Ø5.0 through at X {−267, −203} × Z {477, 501, 525}. Edge: both X ends 2× Ø3.3 × 13.5 at Y 553.5, Z {490, 525}. |
| `Back_Wall` | −307.5..−162.5; 666.5..676.5; 460..540 | 4× Ø5.0 through at X {−285, −185} × Z {477.5, 492.5}. 2× Ø4.5 through + CB Ø8 × 4.5 (outer face) at X {−260, −220}, Z 467.5. Edge: both X ends 2× Ø3.3 × 13.5 at Y 671.5, Z {490, 525}. |
| `End_Minus_X` | −317.5..−307.5; 548.5..676.5; 460..540 | Ø24 bore at (Y 616.5, Z 485). 2× Ø5.5 + CB Ø9.5 × 5.5 at Y {570, 660}, Z 467.5. 4× Ø4.5 + CB Ø8 × 4.5 at Y {553.5, 671.5} × Z {490, 525}. CBs on the outer face. |
| `End_Plus_X` (nut) | −162.5..−152.5; 548.5..676.5; 460..540 | Same CB holes as `End_Minus_X`. Ø29 bore at (616.5, 485). 6× Ø4.2 through at (Y, Z) (597.5, 485), (603.1, 471.6), (603.1, 498.4), (629.9, 471.6), (629.9, 498.4), (635.5, 485). |

Fasteners (component `Mod X-Roller Fasteners`, SHCS ISO 4762):

| Group | Qty | Axis and head position |
|---|---|---|
| `8x M6x25 (Floor->HGW20CC)` | 8 | −Z, head on the floor at Z 475 |
| `6x M6x16 (ZPlate->Front_Wall)` | 6 | +Y, head seat at Y 541.2 (same seat as the old `M6x20 Top Roller`) |
| `4x M5x18 (End->Floor)` | 4 | head seat at the CB bottom |
| `8x M4x16 (End->Walls)` | 8 | head seat at the CB bottom |
| `2x M4x16 (Back_Wall->Floor)` | 2 | head seat at the CB bottom |
| `6x M5x18 (DFU1605->End_Plus_X)` | 6 | −X, head seat on the flange at X −142.5 |

The 4 `M6x12` of `M6x12 (11)` (sensor mount and chain end into the back wall) are the old bodies, shown again, not new.

Fusion visibility:
- **Show again** in `Old PrintNC X roller (to replace)`: `M12_XRoller_Bottom…`, `M6x12 (1)` (bottom block screws), `M6x12 Bottom Roller (1)`, `M6x12 (11)`, `M5x20 (7)`.
- **Keep hidden** in that group: tube, shim, nut plate, fill plate, tie rods, `M6x12 (1) (1)` (top block screws), `M6x12 (2)`, `M6x20 Top Roller (1)`.
- **Hide** in `Carried by X roller`: `2Z ZPlate Tram Bar` and `M6x20 ZPlate Tram Bar (1)` (D-430).

## Review Focus
1. **Intended screw-in-hole overlaps hiding a real clash:** the whitelist is per fastener group → the one body it threads into (plate or `HGW20CC`), never all fasteners. Any other overlap fails.
2. **Ends of the travel:** −X stop = BF12 riser (X −321.0) against the block (−316.9), so −4.1 mm. +X stop = HM12-60 riser (306.0) against the block (−153.1), so +459.1 mm. Both are computed in the script, not typed in. Sweep in ≤ 5 mm steps and include both ends.
3. **New volume at the front corners** (X −307.5..−297.5 and −172.5..−162.5, Y 548.5..556.5) where the old shim was not: the static clash check must include all carried bodies (Z axis parts).
4. **Flange heads at X −137.5 sit exactly on the old +X extreme:** the envelope gate allows equality (tolerance 0.01), nothing more.
5. **Front wall bearing:** wall bottom (Z 465) on the floor lip, and wall inner face on the floor step (Y 558.5). Both contacts must exist in the model (coincident faces with overlap area > 0), or the Z axis hangs on screws only.

---

### Task 1: Data module and offline checks

**Files:**
- Create: `cad/v6/mod_x_roller.py`

**Interfaces:**
- Produces: `PLATES: dict[str, dict]` → `{'box': (x0,x1,y0,y1,z0,z1), 'cuts': [...], 'holes': [Hole...]}`. `Hole = dict(name, axis 'X'|'Y'|'Z', sign ±1 (drill direction), at (x,y,z) entry point, d, depth (None = through), cb_d, cb_depth, edge bool, thread 'M4'|'M5'|'M6'|None, engage float|None)`. `cuts` = list of `dict(kind='box', box=(...))` or `dict(kind='trough', box=(...), r=4.0, closed_end='-X')`. `FASTENERS: list[dict(group, size 'M6', length, axis, sign, seat (x,y,z), into plate-or-'HGW20CC')]`. `def check() -> list[str]` (failure messages; empty = pass). `def stiffness_report() -> str`. CLI: `python cad/v6/mod_x_roller.py --check` prints the report and exits 1 on any failure.

- [ ] **Step 1: Write the self-checks first** (in `check()`), as asserted rules over the tables:
  - Every plate box lies inside the envelope, and the 5 boxes do not overlap pairwise (zero-volume touching allowed).
  - Every hole lies fully inside its plate: wall to the nearest plate face ≥ 2.0 for tap drills, and ≥ 1.0 under counterbores.
  - Pairwise hole gap ≥ 2.0 within a plate, including the floor's edge holes against the Ø6.5 block holes.
  - Hole to trough or rebate ≥ 1.5 (the floor's +X edge holes against the trough at Z 470).
  - Blind holes: `depth − engage ≥ 2.7`.
  - Each fastener's shank from the seat, taken along its axis, ends inside its `into` plate's hole and never pokes out of the far face. The exceptions are `HGW20CC` and the 6 flange screws, which end at the plate's hole depth.
  - Fastener count = 34. Hole-to-fastener match: every non-bore tap hole has exactly one fastener.
- [ ] **Step 2: Run** `python cad/v6/mod_x_roller.py --check`. Expected: it fails with empty tables (no plates).
- [ ] **Step 3: Fill `PLATES` and `FASTENERS`** from the Builder decisions tables above, verbatim.
- [ ] **Step 4: Add `stiffness_report()`**: St Venant torsion of the old 120 × 80 × 3 RHS (Bredt, steel G 79 GPa) against the open C (floor 15 + 2 walls 10, Σ bt³/3, 6061 G 26 GPa). Add bending EI about the horizontal axis for both. Print GJ and EI with the ratio. Add one line: the end plates make it a short closed cell; adding a lid is the stiffening option (owner's call, D-429).
- [ ] **Step 5: Run** `--check`. Expected: `PASS`, then the stiffness lines.
- [ ] **Step 6: Commit** `cad/v6/mod_x_roller.py` (`git add` first, then `python tools/codemap.py`, and commit `.claude/CODEMAP.md` with it).

### Task 2: Fusion build

**Files:**
- Create: `tools/fusion/v6_mod_x_roller_build.py`

**Interfaces:**
- Consumes: `PLATES`, `FASTENERS` from `cad/v6/mod_x_roller.py`. The file is exec'd into a dict with an absolute path from `REPO`, since Fusion's Python does not have the repo on `sys.path`.
- Produces: in `Type_0_v6_Mod_X_Roller`, a top-level component `V6 Mod X-Roller (6061-T6)` with bodies `Floor`, `Front_Wall`, `Back_Wall`, `End_Minus_X`, `End_Plus_X` (material Aluminum 6061 if the library has it). Also a top-level component `Mod X-Roller Fasteners` with one body per screw, named `<group> #n`. Re-running replaces both components (idempotent).

- [ ] **Step 1: Guard:** the active document must be `Type_0_v6_Mod_X_Roller`, else raise. Never save.
- [ ] **Step 2: Build plates** with `TemporaryBRepManager`: box → subtract cuts (the trough is a box with an R4 cylinder pair at the closed end) → subtract holes (cylinder + CB cylinder). Then add them inside a `BaseFeature` (start/`bRepBodies.add`/finish).
- [ ] **Step 3: Build fasteners** as head cylinder (M6 Ø10 × 6, M5 Ø8.5 × 5, M4 Ø7 × 4) plus shank at nominal Ø × length from the seat.
- [ ] **Step 4: Set visibility** exactly as the "Fusion visibility" lists.
- [ ] **Step 5: Run** through `fusion_mcp_execute` (not read-only). Expected print: 5 plates with volumes, 34 fasteners, and the hidden/shown counts. The timeline must stay healthy.
- [ ] **Step 6: Commit** the script and regenerated CODEMAP.

### Task 3: Fusion checks (read-only)

**Files:**
- Create: `tools/fusion/v6_mod_x_roller_check.py`

**Interfaces:**
- Consumes: the components from Task 2. It reads the whitelist from `FASTENERS[i]['into']` in the data module.
- Produces: printed `PASS`/`FAIL` per gate and a final summary line. It raises on any FAIL, so the tool reports an error.

- [ ] **Step 1: Gates, each printing only its failures and one count line:**
  1. Timeline: 0 unhealthy items.
  2. Static clash at home: new plates and fasteners against every visible solid body in the design. Allowed: plate-to-plate touching (volume < 0.01 mm³), and each fastener only with its `into` body.
  3. Contact: `Front_Wall` with the floor lip (Z 465) and with the step (Y 558.5). For each pair of coincident planar faces the overlap area must be > 0, printed.
  4. Envelope: plates inside the envelope; plates and fasteners inside X −322.5..−137.5 (+0.01).
  5. Travel sweep: compute the −X and +X limits from the riser and block bodies. Move the new plates and fasteners by dx in ≤ 5 mm steps plus both ends (temporary copies, `transform`), and intersect them with `Gantry & X drive (fixed)` and `Travel limits (fixed)` bodies (bbox prefilter). There must be 0 clashes.
  6. DFA reach: for every new screw, a Ø6 × 80 hex-key cylinder from the head outward along the axis, and the open top for vertical screws. Report the obstructing bodies. Z-plate screws may be blocked by Z-axis parts: report those as assembly order (as in PrintNC), not as a failure.
- [ ] **Step 2: Run** read-only. Expected: all gates PASS, and DFA notes listed.
- [ ] **Step 3: On a FAIL**, fix the data module (Task 1 tables, re-run `--check`), re-run the build, then re-run the check. Do not loosen a gate.
- [ ] **Step 4: Commit.**

### Task 4: Record and hand over
- [ ] Add a short "Builder decisions (77th session)" section to the spec. Use the plate table in one line per plate, the fastener counts, the stiffness numbers and the check results.
- [ ] Update the `docs/tasks/README.md` row 35, `docs/HANDOVER.md` (new top entry, archive the oldest) and `.claude/NEXT_PROMPT.md`. Next is STEP exports (face-only), BOM (`M12` loses the shim and maybe the tram plate; new X plates line; fasteners in `X21`), edge jigs, the port into `Type_0_v6`, then P3.
- [ ] Run `python tools/codemap.py --check` (pass), commit, push.
