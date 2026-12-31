# Type 0 CNC: code map

Read this first. Sections marked `AUTO` are rewritten by `python tools/codemap.py`; edit the
rest by hand. Line numbers in `AUTO:where` are exact; docs are indexed by heading or D-number
because they grow every session.

## Overview
- A DIY CNC mill in planning. **The live CAD is the Fusion 360 document `Type_0_v6.1`** (D-488: plain solid copies,
  no timeline; project CNC mill). `Type_0_v6` and older are history. It is **not in git**. Saving is allowed if the model is not broken (D-453), with a version note.
- The repo holds the decisions, BOM, design notes, price checks, calc scripts (Python 3.13) and the
  LinuxCNC config. `cad/v2`, `cad/type0_*.py`, `cad/v4` are history (fixed gantry, V4).
- No build. Scripts: `python tools/<script>.py` (PowerShell: set `$env:PYTHONUTF8=1` first; stdlib; some need numpy/scipy/
  matplotlib/openpyxl; `cad/` needs `pip install cadquery`). Checks: `python tools/v5_sizes.py`
  (prints PASS), `python tools/v5_parts_check.py`, `python tools/codemap.py --check`.
- Fusion scripts (`tools/fusion/*.py`) run inside Fusion through the MCP `fusion_mcp_execute`
  (paste the file; `readOnly` for checks). Never with `python`. Most `v6_*.py` scripts were written for `Type_0_v6`: check body names before running one on `Type_0_v6.1`.
- LinuxCNC: `linuxcnc linuxcnc/type0/type0_sim.ini`, then `python linuxcnc/type0/sim/test_sim.py`
  (needs a LinuxCNC 2.9 PC or Debian 12 Docker; `docs/linuxcnc.md` §4).

## Directory tree
<!-- AUTO:tree -->
```
.claude/  (4 files)  # settings.json (BOM hook), this map, TASKS.md, NEXT_PROMPT.md
cad/  (337 files)  # type0_layout.py / type0_drawings.py: v1 CadQuery layout (history)
  out/  (14 files)  # v1 outputs (history)
  pcb/  (17 files)
  v2/  (104 files)  # CadQuery fixed-gantry design (history, D-137); bench, enclosure, printed parts still used
    out/  (87 files)  # generated STEP/PNG/SVG/JSON from cad/v2 scripts
  v4/  (31 files)
    jlc-step/  (31 files)  # V4 per-part STEP for JLC quotes (task 29, on hold), README inside
  v6/  (88 files)  # jlc-step/ (V6 STEPs for JLC, README inside), print/ (P1S jigs, X-roller lid), mod_x_roller.py (X-roller data), mod_*_roller_jigs.py
  v7c/  (11 files)
  vendor/  (70 files)  # manufacturer STEP/PDF (real parts: use these, never stand-ins), README inside
    drawings/  (13 files)  # supplier drawings (LiMo ends, HM12-60, MH coupling, spindle clamp)
docs/  (311 files)  # the project: decisions, BOM, design notes, price checks (see Docs map)
  archive/  (10 files)
  img/  (34 files)
  knowledge/  (9 files)
  sketches/  (67 files)  # SVG sketches from tools/task28_sketches.py
  superpowers/  (33 files)  # specs/ and plans/ (design docs and step plans, dated)
  tasks/  (27 files)  # one file per task + README.md (task table, rules, state)
  v7c/  (14 files)
firmware/  (4 files)
  keyboard/  (4 files)
linuxcnc/  (15 files)
  type0/  (15 files)  # LinuxCNC 2.9 config: type0.ini + HAL, Mesa 7I76EU
    sim/  (6 files)  # simulator ini builder + checks
tools/  (154 files)  # calc scripts, BOM generators, hook
  blender/  (4 files)  # scripts run inside Blender 5.3 via the Blender MCP (exec(open(...).read()))
  fusion/  (59 files)  # scripts run inside Fusion via fusion_mcp_execute (not python)
  pcb/  (1 files)
  twin/  (24 files)
```
<!-- /AUTO:tree -->

## Entry points
- **Sessions:** `.claude/NEXT_PROMPT.md` → `.claude/TASKS.md` → `docs/tasks/README.md` (task table,
  rules, last D-number) → the task file. `docs/HANDOVER.md` = last two sessions; older in
  `docs/handover-archive.md`.
- **Keyboard firmware (QMK, never compiled):** `firmware/keyboard/type0_60/` (readme inside); board: `cad/pcb/`.
- **Owner's list:** `docs/owner-todo.txt`. **Dated plan:** `docs/commissioning-timeline.md`; the eight orders: `docs/phase1-schedule.md` (check: `python tools/bom_orders.py`). Cost cuts, task 42: `docs/bom-cost-cut.md`. Open design issues: `docs/design-issues.md`,
  `docs/open-questions.md`, `docs/spec-gaps.md`.
- **BOM edit:** `docs/bom.csv` → hook `tools/bom_hook.py` (PostToolUse on Write|Edit, in
  `.claude/settings.json`) → the 5 generators.
- **V5 work:** spec `docs/superpowers/specs/2026-11-26-v5-printnc-design.md`, plan
  `docs/superpowers/plans/2026-11-26-v5-printnc.md` (Tasks 1–8), model log `docs/v5-model.md`.
- **Fusion:** `tools/fusion/v5_y1_place.py` then `tools/fusion/v5_y2_place.py` then `tools/fusion/v5_roller_screws.py` then `tools/fusion/v5_y_seats.py` then `tools/fusion/v5_x_place.py` (beam, X axis) (write; separate calls), `tools/fusion/v5_check_task4.py` (read-only). Fusion can `exec` the repo file (see `docs/v5-model.md`, Y axis finish).

## Data flow (who reads what)
```
docs/bom.csv ─(tools/bom_hook.py, on edit)─┬→ tools/gen_bom_md.py      → docs/bom.md
                                           ├→ tools/gen_phase1_xlsx.py → docs/phase1-bom.xlsx
                                           ├→ tools/gen_phase1_cost.py → docs/phase1-cost.md
                                           ├→ tools/build_open_links.py + open_links_template.py → tools/open_links.py
                                           └→ tools/gen_wave1_sheet.py (+ docs/phase1-schedule.md) → docs/wave1-order-sheet.md
tools/v5_sizes.py:sizes() → tools/v5_beam.py ; numbers copied by hand into docs/v5-sizes.md, Fusion params
tools/v4_sizes.py:sizes() → tools/v4_frame_stiffness.py → tools/v4_joint_sweep.py
docs/v5-parts.md → tools/v5_parts_check.py (every "How made" cell valid)
cad/v2/type0_v2.py → cad/v2/assembly.py → out/assembly/assembly_data.json → cad/v2/enclosure.py, base_cores_sketch.py
                     assembly.py imported by render_views.py, render_steps.py, base_cores_sketch.py (all history)
cad/vendor/*.step → cad/v2/assembly.py, tools/build_fusion_parts.py; imported by hand into Fusion
linuxcnc/type0/type0.ini → sim/make_sim_ini.py → type0_sim.ini (sim_*.hal) → sim/test_sim.py
```

## Script index
<!-- AUTO:scripts -->
- `cad/type0_drawings.py` (133) Dimensioned 2D views generated from the same parameters as type0_layout.py.  
  class Svg, side(t, rack_off, znose, name, title), front()
- `cad/type0_layout.py` (233) Type 0 CNC: parametric layout (CadQuery).  
  derive(p), box(x0, x1, y0, y1, z0, z1), build(t, x, znose, rack_pos), export(), report()
- `cad/v2/assembly.py` (553) Type 0 v2 full assembly (task 4, D-102 ... D-107).  
  box(x0, x1, y0, y1, z0, z1), cyl(axis, d, l, c), check_stack(), rail(length, axis_dir, origin, up), block(), place(shape, axis_dir, origin, up), ballscrew(length, stub...
- `cad/v2/base_cores_sketch.py` (164) Sketch: PVC cores for the base casting (proposal, not yet in assembly.py).  
  mass_saved(), rect(x0, y0, x1, y1, fill, op, sw_, dash), circ(x, y, r, fill, op), poly(pts, fill, op), text(x, y, s, anchor, c, sz, w), page(name, title, body, w, hgt)...
- `cad/v2/beam_options.py` (145) Task 22 beam assessment (D-143, D-145): stiffness and mass of the beam options,  
  rect_I(b, h), tube(z, y, t), defl(ei), twist(gj), row(name, eiy, eiz, mass, gj, note), bow(e_bar, strain, length)
- `cad/v2/bench.py` (452) Type 0 v2 timber bench (task 3, D-97): bolted CLS frame, 2 x 18 mm ply top, cabinet front-left,  
  boxes(), equipment(), cut_items(), nest_timber(items), sheet_parts(), nest_sheets(parts), load_check(), svg(name, title, body, w, h), rect(x0, y0, x1, y1, fill, op, sw...
- `cad/v2/enclosure.py` (148) Type 0 v2 enclosure (D-87): 12 mm MDF box on the bench around the machine, top-hinged front door with window.  
  extents(), model(), svg_views(win), cutlist()
- `cad/v2/gantry_parts.py` (86) Task 22 step 4: basic STEP models of the JLC gantry parts, for a price quote only.  
  box(x0, x1, y0, y1, z0, z1), holes_y(wp_solid, pts, dia, depth, y_face, direction), holes_z(wp_solid, pts, dia, z0, z1)
- `cad/v2/gantry_parts_sketch.py` (172) Task 22 step 4, before the STEP: gantry parts G01-G03 as a PROPOSAL for the owner (docs/task22-step4.md).  
  rect(ax, x0, y0, x1, y1, fc, ec, lw), dim(ax, p0, p1, t, off, fs), note(ax, x, y, t, fs), beam_section(ax, x_end)
- `cad/v2/gantry_sketch.py` (285) Task 22 step 1: moving-gantry sketch (D-137, D-138). Numbers + one PNG, no STEP.  
  r50(x), y_case(front_extra), tub_kg(L, floor_t, wall_top, back, core_d), rect(ax, x0, y0, x1, y1, fc, ec, lw), dim(ax, p0, p1, text, off, fs)
- `cad/v2/open_items_sketch.py` (186) Sketch of the two open items (19 Nov 2026), numbers measured in Fusion `Type_0_v3`.  
  rect(ax, x0, x1, y0, y1, fc, ec, lw), tube(ax, x0, x1, y0, y1, t), hexnut_side(ax, x0, x1, z0, z1), screw(ax, yc, z_seat, head_h, fc, label)
- `cad/v2/printed_parts.py` (123) Type 0 printed parts (D-100), for the owner's Bambu Lab P1S printers (256 x 256 x 256 build).  
  fan_grill(size, pitch, t, hole_d, open_d, ring_w, ring_pitch, spokes), grommet_frame(), grommet_membrane(), grommet_ring(), estop_body(), estop_lid(), bbox(shape)
- `cad/v2/rail_seat_sketch.py` (63) Sketch: rail-seat recess options (review finding 3). Sections at true proportions.  
  rect(ax, x0, x1, y0, y1), panel(ax, title, body, bar, rec, depth, bad, dams, rail_c, note, air)
- `cad/v2/render_steps.py` (128) Step-by-step assembly pictures from the CadQuery model (for docs/assembly-steps.md).  
  pads(), owner(name), draw(ax, parts, lo, hi, elev, azim, zoom)
- `cad/v2/render_views.py` (62) Render the assembly views (PNG) with matplotlib from the CadQuery model.  
  mesh(shape, tol), shaded(tris, col), draw(ax, parts, elev, azim, title)
- `cad/v2/sketch_3piece.py` (119) Type 0 v2 (scaled down, D-71): 3-piece epoxy-granite frame concept sketch.  
  derive(p), svg(name, w, h, title, body), R(x0, y0, x1, y1, fill, op, dash), T(x, y, s, a, sz, c, b), top(), front()
- `cad/v2/steel_gantry_sketch.py` (343) Steel SHS gantry layout (D-164): boxes, clash check, one PNG. No STEP. All of it is a PROPOSAL.  
  add(name, group, x, y, z, mat), mid(c, w), allowed(a, b), place(b, sy, xs, zn), gap(p, q), status(r), keep(prefix), draw(ax, u, v, sy, xs, zn, pick, order, alpha), lab...
- `cad/v2/type0_v2.py` (131) Type 0 v2 (flat-sized, D-71/D-73): parametric layout.  
  derive(p), box(x0, x1, y0, y1, z0, z1), build(t, x, znose), report()
- `cad/v2/vallder_profiles.py` (191) Vallder X-axis extrusions vs the JLC step-4 beam (task 22, docs/beam-extrusion-check.md).  
  props(pts), section(loops), dxf_loops(p), rect(x0, y0, x1, y1), defl(ei), twist(gj), bredt(am, s_over_t), channel_width(lp, depth, yc)
- `cad/v6/mod_x_roller.py` (302) V6 Mod X-Roller (task 35; D-429, D-430): plates, holes and fasteners as plain data.  
  H(name, axis, sign, at, d, depth, cb_d, cb_depth, edge, thread, engage), F(group, size, length, axis, sign, seat, into), hole_segment(plate, h), seg_gap(s1, s2), box_s...
- `cad/v6/mod_x_roller_jigs.py` (211) PETG edge drill jigs for the V6 Mod X-Roller plates (task 35; D-428 method, D-429..D-431).  
  box(x0, x1, y0, y1, z0, z1), jig(p), move(shape, rows), plate_in_jig(p, pre), check(name, p, j), main()
- `cad/v6/mod_x_roller_lid.py` (105) PETG press-fit lid for the V6 Mod X-Roller (task 35, D-431).  
  box(x0, x1, y0, y1, z0, z1), opening(), ribs(), lid(), check(s), main()
- `cad/v6/mod_y_roller_jigs.py` (167) PETG edge drill jigs for the V6 Mod Y-Roller plates (P2 step 1e; D-426, D-428).  
  box(x0, x1, y0, y1, z0, z1), jig(p), move(shape, rows), plate_in_jig(p, other_edge), check(name, p, j), main()
- `linuxcnc/type0/sim/make_sim_ini.py` (34) Write ../type0_sim.ini from ../type0.ini, swapping the hardware HAL files for the
- `linuxcnc/type0/sim/test_sim.py` (266) Checks the Type 0 config in the simulator. Start LinuxCNC first:  
  hal(cmd), sig(name), pin(name), check(label, ok), wait(cond, timeout), machine_on(), home(joint, timeout), mdi(cmd, timeout), motors(), check_on(label, on, ok)
- `tools/atc_carrier_stiffness.py` (63) ATC front carrier: hand estimate of fork displacement at the pickup (D-303, D-304).  
  cant(EI, L), fk12_tilt(k_theta), report(name, parts)
- `tools/bellows_height_sketch.py` (45) Sketch for the owner: 245 against 265 tall side bellows, to scale (sizes read from Type_0_v6, 12 Dec 2026).  
  draw(ax, tall, zoom)
- `tools/blender/animate.py` (449) Animate the Type_0_v6 axes (task 36): a short demo pass over the fixture plate.  
  axis_of(o), groups(), animate(path), reset_pose(), clear_clip(), motion_clip(rapid, plunge, feed), tool_change_clip(drop, take), film_clip(drop, take)
- `tools/blender/render_clip.py` (53) Render the task-36 clips (or single check frames) in a headless Blender, no MCP and no UI:
- `tools/blender/render_setup.py` (768) Blender 5.3 scene setup for renders of Type_0_v6 (task 36). Runs inside Blender via the MCP:  
  pick_dlss(), setup_cycles(samples), materials(), assign_materials(), add_lights(), set_doors(open_), rack_parts(), set_rack(dy), set_view(view), add_cameras(names), im...
- `tools/blender/render_views.py` (103) F12 Cycles renders of the task-36 cameras, one deferred job per MCP call (Blender 5.3 UI).  
  render(view, out, samples, percent), render_stills(out_dir, views, samples, percent, prefix), render_animation(view, out_dir, samples, percent), check_is_finished()
- `tools/bom_hook.py` (51) Claude Code hook: re-run the BOM generators after docs/bom.csv is edited.  
  main()
- `tools/bom_orders.py` (78) The eight orders and the stages of the build (D-531, D-533), shared by the BOM generators.  
  load(), price(r), in_order(rows, n), problems(rows), main()
- `tools/build_fusion_parts.py` (46) Build exact parts for Type_0_v3 from the vendor STEP files.  
  rail(length, pitch), main()
- `tools/build_open_links.py` (23) Rebuild tools/open_links.py with the current parts list embedded. Run: python tools/build_open_links.py  
  vendor(u)
- `tools/cable_colours_sketch.py` (52) Cable colours for the owner's approval, on a plan view of Type_0_v6 (route points from docs/v6-cable-schedule.  
  run(col, *pts)
- `tools/codemap.py` (153) Regenerate the mechanical sections of .claude/CODEMAP.md (tree, script index, where-index).  
  files(), tree(fs), sig(fn), symbols(fs), where(), main()
- `tools/cure_heat.py` (40) Curing heat estimate for the epoxy-granite castings with Ampreg 30 + 3X Slow (D-122).
- `tools/fusion/v5_check_task4.py` (115) Read-only check of Type_0_v5 for V5 plan Task 4 (run through fusion_mcp_execute, readOnly). 1. timeline warnin  
  bodies(root), run(_context)
- `tools/fusion/v5_roller_screws.py` (75) Cut the gantry-to-roller M6x12 screws that the Y plate rods hit to M6 x 9 (D-373). Run through fusion_mcp_exec  
  run(_context)
- `tools/fusion/v5_x_place.py` (181) V5 beam and X axis (plan Task 5, bundle C part 1). Run through fusion_mcp_execute (not read-only) after v5_y1_  
  mat(dx, ybase, zc), box(x0, x1, y0, y1, z0, z1), xcyl(x0, x1, y, z, r), rrect(x0, x1, y0, y1, z0, z1, r), copy(body, m), run(_context)
- `tools/fusion/v5_y1_place.py` (313) Place the Y1 vendor parts in Type_0_v5 (V5 plan Task 4, item 2). Run through fusion_mcp_execute (not read-only  
  mat(cols, t_mm), run(_context)
- `tools/fusion/v5_y2_place.py` (143) Place the Y2 parts in Type_0_v5 (V5 plan Task 4, item 2). Run through fusion_mcp_execute (not read-only) AFTER  
  move(dx_mm), turn_about_y(x_mm, z_mm), placed(t1, extra), run(_context)
- `tools/fusion/v5_y_seats.py` (66) Y rail seats (V5 plan Task 7, bundle E2): the cured epoxy seat under each Y HGR20, as bodies. Run through fusi  
  run(_context)
- `tools/fusion/v61_holes_right.py` (137) Type_0_v6.1: draws the missing holes and puts the wrong ones right (task 40, D-520; tables a and b of  
  at(ax, t, uv), ring(ax, t, uv, r, n), shift(tmp, b, d), run(_context)
- `tools/fusion/v6_add_screws.py` (62) Puts the screws, nuts and washers of Type_0_v6 that never reached Type_0_v6.1 into it (26 Dec 2026, D-518).  
  main()
- `tools/fusion/v6_atc_change_check.py` (213) Read-only checks of the gantry, splash tub and ATC cover in Type_0_v6 (high-priority fixes plan,  
  bodies(root, match), moved(body, dx, dy, dz), boxes_touch(a, b), overlap(a, b), report(ok, text), check_gantry(root), box(x0, x1, y0, y1, z0, z1), common(a, b), rack_s...
- `tools/fusion/v6_bellows_265.py` (71) Side bellows 265 tall, folds 15 deep inwards (D-447, 12 Dec 2026). Run inside Fusion AFTER exec of  
  enclosure(root), pleats(s, y0, y1, n), check(root), run(_context)
- `tools/fusion/v6_bellows_check.py` (66) Read-only: do the enclosure's side bellows fit at a given height and fold depth? Type_0_v6, 12 Dec 2026.  
  near(root), check_bellows(root), x_reach(root), run(_context)
- `tools/fusion/v6_bench_doors.py` (77) Bench doors for the smaller-enclosure sketch (23 Dec 2026, not approved). Run inside Fusion after v6_small_enc  
  run(_c)
- `tools/fusion/v6_cabinet_3zone_layout.py` (303) Rearrange Type_0_v6 Electronics Cabinet into Strict 3-Zone Isolation (D-409).  
  mm(v), set_world_transform(occ, target_world), translate_world(occ, dx_mm, dy_mm, dz_mm), align_bbox_world(occ, target_min_x, target_min_y, target_min_z, target_cx, ta...
- `tools/fusion/v6_cable_chain.py` (126) Cable chain E14 (MHTNC 25 x 77, R75) on X and Y, its printed supports, and the mini PC's two screws (D-503, 25  
  box(x0, x1, y0, y1, z0, z1), cyl(p, q, d), cut(b, *t), add(b, *t), swap(b), chain(af, am, c, w0, zl, ax), centre(af, am, L), support(u0, u1, uh, face, out, ztop, zh, a...
- `tools/fusion/v6_cable_entry.py` (206) Cable routes (D-507, D-508, D-510): signal through one printed hood over the 65 mm hole at (530, 80); power ap  
  planes(H, W), local(b, ax, ba, sg), cross(s, d, b, ax, ba, sg), sig(xs, ys, zs, zl, yl, xt, xh, yh, xm, zm, x, zb, ym, zt), pw(end, xe, a, x, yc, z, h, y, zt), fil(pts...
- `tools/fusion/v6_coolant_bucket.py` (84) Coolant tank as a 20 L lidded bucket (D-509): replaces the 600 x 400 box, its baffles, sock, pump and drain pi  
  paper(), run(_c)
- `tools/fusion/v6_coolant_collar.py` (172) Coolant collar for Type_0_v6 (D-434; high-priority fixes plan, Task 2 steps 4 and 4a). Run inside Fusion.  
  tb(), pt(x, y, z), polar(r, a, z), cyl(p, q, r), obb(c, u, v, lu, lv, lw), box(x0, x1, y0, y1, z0, z1), add(a, b), cut(a, b), ring_occ(root), jet_point(a, aim, z), bui...
- `tools/fusion/v6_dfu1605_check.py` (48) Read-only clash check of the 3 DFU1605 nuts in Type_0_v6 (P2 step 1a). Run through  
  near(a, b, tol), run(_context)
- `tools/fusion/v6_dfu1605_swap.py` (116) Swap the 3 SFU1610 ballnuts in Type_0_v6 for the real DFU1605 (D-414, D-426, D-427, P2 step 1a).  
  v(t), world(xa, ya, za, o_mm), run(_context), world_of(p), add_nut(app, c, child)
- `tools/fusion/v6_enclosure_bench.py` (341) Type_0_v6 enclosure (2020 extrusion + clear PC, French doors) & 1220x1220 bench + pull-out sump.  
  run(_context)
- `tools/fusion/v6_enclosure_finish.py` (126) Add final enclosure & bench finishing touches in Type_0_v6 (D-407):  
  run(_context)
- `tools/fusion/v6_fasteners.py` (381) Model all missing Type_0_v6 machine fasteners into a dedicated component  
  make_low_shcs(tb, origin_mm, dir_vec, size, length_mm), pt(x, y, z), cyl(tb, p1, p2, r_mm), cone(tb, p1, r1_mm, p2, r2_mm), make_shcs(tb, origin_mm, dir_vec, size, len...
- `tools/fusion/v6_inboard_enclosure.py` (206) Remodel V6 Enclosure as compact Datron-style 690 x 910 x 820 mm inboard wet-zone box  
  run(_context)
- `tools/fusion/v6_keyboard_parts.py` (120) Keyboard assembly for the HMI, makeable parts (23 Dec 2026, not approved). Run inside Fusion AFTER v6_small_en  
  run(_c)
- `tools/fusion/v6_mod_x_roller_build.py` (173) Build the V6 Mod X-Roller plates and fasteners in Type_0_v6_Mod_X_Roller (task 35; D-429, D-430).  
  build_plate(tb, data, name), build_screw(tb, data, f), run(_context)
- `tools/fusion/v6_mod_x_roller_check.py` (208) Read-only checks of the V6 Mod X-Roller in Type_0_v6_Mod_X_Roller (task 35, plan Task 3).  
  run(_context)
- `tools/fusion/v6_mod_x_roller_export.py` (138) Export the V6 Mod X-Roller plates from Type_0_v6_Mod_X_Roller as JLCCNC STEPs (task 35, D-429..D-431).  
  run(_context)
- `tools/fusion/v6_mod_x_roller_import.py` (161) Make a new design for a plate-built X roller (like the V6 Mod Y-Rollers, D-425) with the  
  run(_context)
- `tools/fusion/v6_mod_x_roller_port.py` (147) Port the V6 Mod X-Roller into Type_0_v6 (task 35 step 4; D-429..D-431).  
  run(context)
- `tools/fusion/v6_mod_y_roller_export.py` (146) Export the V6 Mod Y-Roller plates from Type_0_v6 as JLCCNC STEPs (P2 step 1d, D-424..D-427).  
  run(_context)
- `tools/fusion/v6_monitor_console.py` (177) Build V6 HMI Console (27-inch portrait monitor, 15 mm bezel + Isolator/E-Stop/VFD control panel  
  run(_context)
- `tools/fusion/v6_mount_pneumatic_panel.py` (184) Mount the Zero-Stand-In SMC Pneumatic Panel onto Type_0_v6 (Option 2: Right Bench Exterior, D-410).  
  mm(v), panel_to_world(lx, ly, lz), matrix_panel_aligned(lx, ly, lz), matrix_valve_on_panel(cx_l, cy_l, base_z_l, native_x_mid), run(_context)
- `tools/fusion/v6_open_backplate_design.py` (215) Build the 820 x 310 mm Open-Backplate 3-Zone Electronics Assembly in the active Untitled design.  
  mm(v), rot_matrix(x_vec, y_vec, z_vec), place_by_bbox(root, comp, rot_vecs, min_x, min_y, min_z, cx, cy, cz), make_din35_rail(comp, name, x0, x1, yc), run(_context)
- `tools/fusion/v6_pneumatic_panel.py` (187) Assemble the Type_0_v6 External Pneumatic Panel (320 x 320 x 4 mm) from official SMC STEP files.  
  mm(v), set_occ_matrix(occ, m), make_trans(dx_mm, dy_mm, dz_mm), make_valve_matrix(cx_mm, cy_mm, base_z_mm, native_x_mid_mm), run(_context)
- `tools/fusion/v6_real_2020_and_hinges.py` (309) Replace all 28 enclosure extrusions using the REAL vendor STEP (cad/vendor/2020_alu_section.step)  
  run(_context)
- `tools/fusion/v6_reposition_cab_and_pneumatics.py` (110) Shift V6 Electronics Assembly + E02 Mini-PC forward by -180 mm in Y, and mount  
  mm(v), run(_context)
- `tools/fusion/v6_small_enclosure_console.py` (197) Monitor, arm, keycaps and the control panel. The keyboard's housing, base and mount are in v6_keyboard_parts.p  
  tidy(enc, doors, T), run(_c)
- `tools/fusion/v6_small_enclosure_locker.py` (71) Concept sketch: tool locker with a sloped lid over the low right bay (23 Dec 2026, not approved). Run inside F  
  run(_c)
- `tools/fusion/v6_small_enclosure_sketch.py` (125) Concept sketch of a smaller enclosure (23 Dec 2026, not approved; bench flush with the enclosure). Run inside   
  run(_c)
- `tools/fusion/v6_tub_spacers.py` (173) Splash tub spaced off the Y frame, top-cover side bolts lowered, splash extensions dropped (high-priority fixe  
  tb(), box(x0, x1, y0, y1, z0, z1), op(a, b, kind), keep(a, *lims), add(a, b), drill(a, axis, u, v, d, lo, hi), moved(b, dx, dy, dz), occ(root, text), swap(o, new, feat...
- `tools/fusion/v6_y1_sensor_screws.py` (51) Add `Y1 2x M6x12 SHCS (Sensor->Sideplate)` to `Mod Y-Roller Fasteners` in Type_0_v6 (D-427,  
  run(_context)
- `tools/fusion/v6_y_riser_back.py` (27) Y front BK12 blocks 5.65 further back so the 725 screws seat (D-486, 24 Dec 2026). Already run: the result is   
  run(_c)
- `tools/fusion/v6_zplate_15.py` (197) 15 mm steel Z plate in Type_0_v6 (D-457, 14 Dec 2026). Run inside Fusion after exec of this file, one step per  
  design(), occ(path), movers(), unhealthy(), table(), compare(before_json), link(name), shift(occs, dy), plate(), sensor(), relink(), pocket()
- `tools/fusion/v7c_bed_build.py` (129) Drawing part of v7c_bed_cad.py (run that one). BUILD runs inside Fusion after COMMON; REPLACED: rows of before
- `tools/fusion/v7c_bed_cad.py` (137) Type_0_v7C, CAD task 3: the bolted steel bed (design section 3.1), drawn in the component "Bed (v7C)".  
  show(message)
- `tools/fusion/v7c_bench.py` (207) Type_0_v7C, CAD task 7, first half: bench, electronics bay, drain and cables, in the component "Bench (v7C)".  
  runs(), apart(R)
- `tools/fusion/v7c_boxes.py` (36) Exports the box, volume and visibility of every body of an open Fusion document (read-only), millimetres.  
  export(out, doc)
- `tools/fusion/v7c_caps.py` (71) Printed roller end caps (D-561): PrintNC's own parts, fitted to v7C's tubes. Writes cad/v7c/print/roller_cap_*  
  parts(path, names), box(x0, x1, y0, y1, z0, z1), rod(ax, u, v, a, b, d), slot(x), y_cap(b), x_cap(b, side)
- `tools/fusion/v7c_enclosure.py` (157) Type_0_v7C, enclosure (D-563, D-565, D-567): a sealed cell round the wet middle, inside one plain box, in "Enc  
  cls(name, x0, x1, y0, y1, z0, z1, long), acm(name, a, b, *box), sizes(names)
- `tools/fusion/v7c_hide.py` (53) Type_0_v7C, CAD task 2: hides (never deletes) what v7C drops from v6.1, and marks each body with the reason.  
  hide(drop)
- `tools/fusion/v7c_lib.py` (150) Shared by the v7C drawing scripts: text that runs inside Fusion before each of them (COMMON), and two small he  
  say(message)
- `tools/fusion/v7c_move.py` (40) Type_0_v7C: moves whole v6.1 bodies that stay as they are but stand somewhere else in v7C, and marks each with  
  move(table)
- `tools/fusion/v7c_plates.py` (168) Type_0_v7C, CAD task 5: the seven plates sawn from flat bar and drilled by the owner (design section 3.3), com
- `tools/fusion/v7c_rack.py` (155) Type_0_v7C, CAD task 6: the tool rack without bent sheet (design section 3.4), component "Tool rack (v7C)".
- `tools/fusion/v7c_rollers.py` (194) Type_0_v7C, CAD task 4 and final v7 (D-561): Y and X rollers from tube with printed end caps, in "Rollers (v7C
- `tools/fusion/v7c_save.py` (19) Saves Type_0_v7C (and only that document) with a version note, and prints its version and saved state.
- `tools/fusion/v7c_screws.py` (112) Type_0_v7C, CAD task 8: rails, beam holes and screws put right, in "Rails and screws (v7C)".
- `tools/fusion/v7c_show.py` (30) Type_0_v7C: everything that is in the final design is shown; only what v7C replaces is hidden (the owner's wis
- `tools/fusion/v7c_xfold.py` (108) Type_0_v7C, enclosure plan task 1 (D-563): the X motor folded behind its screw, in "X drive (v7C)".
- `tools/gen_bom_md.py` (52) Regenerate docs/bom.md from docs/bom.csv. Run from the repo root: python tools/gen_bom_md.py  
  esc(s)
- `tools/gen_phase1_cost.py` (27) Regenerate docs/phase1-cost.md from docs/bom.csv: cost by order (all lines, D-533).
- `tools/gen_phase1_xlsx.py` (61) Regenerate docs/phase1-bom.xlsx from docs/bom.csv. Run from the repo root: python tools/gen_phase1_xlsx.py (th  
  label(u), put(r, c, v, bold, fmt, col)
- `tools/gen_tube_grinding_drawing.py` (41) Drawing for a grinding quote: the three V6 tubes that carry rails. Sizes from docs/bom.csv G16 and
- `tools/gen_wave1_sheet.py` (110) Write docs/wave1-order-sheet.md from docs/bom.csv (task 15).  
  sched_total(), vendor(link), cell(s), main()
- `tools/nameplate_sketch.py` (114) Sketch: two brass plates for the Type 0 with no shared information (25 Dec 2026, proposal): an oval works plat  
  glyphs(s, cap, fp), line(ax, s, x, y, cap, fp, col, ha), arc(ax, s, a, b, cap, fp, col, gap, top), boss(ax, x, y, r, hole), works(ax), data(ax), fields(draw), opened(m...
- `tools/open_links.py` (87) Shop the Type 0 CNC parts list one vendor at a time (standalone: the links are built in).  
  firefox_cmd(), open_tabs(ff, urls, batch), main()
- `tools/open_links_template.py` (87) Shop the Type 0 CNC parts list one vendor at a time (standalone: the links are built in).  
  firefox_cmd(), open_tabs(ff, urls, batch), main()
- `tools/pcb/keyboard_board.py` (58) Key board for the HMI console: one 4 x 5 MX switch board; three side by side make the 12 x 5 keyboard (23 Dec   
  net(n), tr(l, n, *q), part(lib, name, ref, x, y), wire(ref, x, y, n, d), text(s, x, y, h), cli(*a)
- `tools/portal_overhang.py` (48) Portal beam overhang check (open question 11). Hand calculation, no FEA.
- `tools/step_to_gltf.py` (152) STEP assembly -> binary glTF (.glb) for Blender, keeping part names and colours (task 36).  
  convert(step, out, tol_mm, ang_tol), check(glb)
- `tools/step_to_mm.py` (40) Rewrite STEP files in millimetres (in place) and check them, for JLCCNC uploads.  
  convert(path)
- `tools/task28_sketches.py` (147) Task 28 sketches: Z and X motor belt folds, and the footprint comparison.  
  svg(w, h, body, vb), rect(x0, y0, x1, y1, fill, stroke, dash, label, ls, op), text(x, y, t, size, anchor, color), line(x0, y0, x1, y1, color, w, dash), z_fold(), x_fol...
- `tools/twin/casting_handling.py` (147) Casting: air under the steel plate (3.5), lifting and turning (3.8), coolant to the drain and the seam (3.9) o  
  check(name, ok, text), air(), lift(), film(q, s, nu), water()
- `tools/twin/cure_tent.py` (189) Curing tent: heat loss, warm-up, lag and self-heating of the V6.1 casting (docs/must-verify.md 3.7).  
  ua(size, case, layers, wall_pir, floor_pir), rate(kin, T, a, cap), run(UA, pmax, mat, kin, raised, h_air, t_first, vent, dt, dx, adiabatic, cap, max_h), main()
- `tools/twin/fastener_check.py` (209) Digital twin part 2: does every screw in Type_0_v6.1 fit its holes? (docs/must-verify.md 4.3 and 4.10)  
  frame(a), points(q), probe(d, F, cache), judge(d, F, P), register(F, path), plant(d, F), main()
- `tools/twin/fastener_counts.py` (113) Digital twin part 2: screws, nuts and washers needed against the parts list (docs/must-verify.md 4.10).  
  bought(), needed(F), unregistered(d, F, used), table(N0, N1, T, P, U, src, joints, verbose), main()
- `tools/twin/fasteners.py` (134) Digital twin part 2: finds every screw, stud, nut and washer in Type_0_v6.1 by its shape (D-513).  
  off_axis(p, o, a), class Cyl, columns(b, hole, tol), nominal(d), recognise(b), load(path)
- `tools/twin/fusion_export.py` (122) Digital twin part 2: exports every round face of the open Type_0_v6.1 from Fusion (read-only).  
  class Fusion, main()
- `tools/twin/hal_sim.py` (202) Runs the logic of the real LinuxCNC HAL files (linuxcnc/type0/) without LinuxCNC.  
  read_ini(path), fill_ini(l, ini), parse(text, ini), class Hal, board_pins(text)
- `tools/twin/hm2_names.py` (203) Checks the names and nets of hm2.hal and the other real HAL files without a board.  
  read_ini(path), replace_vars(l, ini), main(cfg, show)
- `tools/twin/hole_check.py` (164) Digital twin part 2: every hole with no screw in it (docs/must-verify.md 4.10).  
  class Hole, holes(b), fill(H, screws, B), size(h), sort_kinds(E, H, screwed), main()
- `tools/twin/motors.py` (78) Motor torque against speed for X, Y and Z (docs/must-verify.md 1.4 and 2.1). Run: python -X utf8 tools/twin/mo  
  need(m, lead, force, j, up), at(name, rpm), main()
- `tools/twin/mould_pressure.py` (145) Mould walls, formers and joints while the casting is tamped (docs/must-verify.md 3.4).  
  check(name, ok, text), pull(d, l, k), side(d, l), bay(s, h, load, bottom, q, nx, nz, modes, terms), widest(h, load, q), main()
- `tools/twin/plate_bow.py` (200) How far the steel base plate bows once the casting is bonded to it (docs/must-verify.md 3.6).  
  solve(a, b), curvature(layers, beams), tube(), bow(strain, e, k, tp, plinth, tubes), strip(E1, t1, E2, t2, strain, L), parts(c), slip(c), bed(c, bolted), rigid(c), sof...
- `tools/twin/power.py` (85) 48 V supply with braking, 13 A plug, heat in the electronics bay (docs/must-verify.md 2.2 to 2.4).  
  supply(), rectifier(p, r, l, c, cycles, dt), plug(), heat()
- `tools/twin/safety_circuit.py` (307) Safety circuit of docs/electrical.md section 2 in every fault state (docs/must-verify.md 1.1, 1.2).  
  hal_texts(o), circuit(o), class Net, run(variant, fault, when, scen, t1, t2, end), faults(o), limit(text), job(a), judge(variant, rs), main()
- `tools/twin/tool_deflection.py` (237) How far the tool moves under load and where it may ring (docs/must-verify.md, line 4.7).  
  bolt(d, As, grip, soft), comp(p, tr, ro), class Set, chain(soft, i, stick, rigid, lift), static(soft, i, stick), mass(items, drop), modes(soft, i, rigid), source(n)
- `tools/twin/tram_plate.py` (193) Tram plate (BOM M12) as a bending plate: how far it lets the tool tip move, by thickness.  
  smear(x, z, t), class Plate, lines(h), disc(c, r0, r1), solve(t, E, nu, held, foot, h, tip, lever, footz), validate(), old(soft)
- `tools/twin/v7_bench_sides.py` (28) Bench of v7: do plywood sides hold it against racking as well as the two diagonal braces they replace (D-567)?  
  brace(b, h, L, n, d), board(b, h, t, s, d, G)
- `tools/twin/v7_final.py` (63) Stiffness of the final v7 and its neighbours, on v7_stiffness.py's model plus three things that one leaves out  
  bend(c, slot), one(n), main()
- `tools/twin/v7_joints.py` (122) Bolted joints of the final v7 with the bolts as drawn: bed, beam to Y rollers, printed end caps with their rod  
  wall(b, t, pts, d, held, h), joint(pts, w1, w2, d, As, grip, head), frame(soft, J, arm, at), top(j, soft, p), main()
- `tools/twin/v7_stiffness.py` (142) One stiffness model for v6.1, v7C, v7G and the mix: same assumptions for all, only sizes differ.  
  solid(), sway(b, h, t, L), closed(b, h, t), web(h, t, L), tram(blocks), bed(kind), move(v, soft, i, plates), main()
- `tools/twin/wires.py` (129) Checks docs/v6-wire-list.csv, one row per core (docs/must-verify.md 2.5). Run: python -X utf8 tools/twin/wires  
  say(ok, text, bad), groups(pairs, ends), main()
- `tools/v4_frame_stiffness.py` (549) V4 frame options (Task 2): mass and hand stiffness of the base tray and upright choices.  
  hollow_rect(b, d, t, ro, ri, step), rect(b, d), steel(sec), kjn_pieces(layout), part(E, G, b, d, y, z, I_own, J, A, As, eg), composite(parts, bonded, block), tray(layo...
- `tools/v4_joint_sweep.py` (40) V4 upright joints as rotation springs (task 28, D-321): how much the nose loses when the  
  spring(k), build(*a), run(label)
- `tools/v4_sizes.py` (129) V4 sizing script (fixed gantry, moving table). All lengths in mm.  
  up(x, steps), up_step(x, step), rail_len(travel), screw_len(travel), critical_rpm(length, dia, k, safety), sizes()
- `tools/v4_wheel_fit.py` (55) V4 ATC wheel fit (Task 6, D-314): how high the wheel may sit under the X carriage.  
  max_centre(y_near, z_bottom), main()
- `tools/v5_beam.py` (166) V5 beam pick (plan Task 2): tall steel tube standing up, both X rails on its front face (D-349).  
  r_out_max(t), r_out_calc(t), section(h, b, t, step), nose_deflection(h, b, t, nose), rail_fit(h, t)
- `tools/v5_matrix.py` (84) V5 weighted idea matrix (docs/v5-idea-matrix.md). Scores 1-5, weighted total out of 100.  
  out(s), total(s)
- `tools/v5_parts_check.py` (42) Check docs/v5-parts.md (plan Task 3): every 'How made' cell is one of the  
  main()
- `tools/v5_sizes.py` (160) V5 sizing script (PrintNC moving gantry, 16-tool rack behind the bed). All lengths in mm.  
  up(x, steps), up_step(x, step), critical_rpm(length, dia, k, safety), rack_row_span(), rack_y_depth(), screw_for_rail(rail), sizes()
- `tools/v6_backplate_mount_detail_sketch.py` (161) True-Scale Cross-Section Sketch: Zero-Cutout Mounting of the 820x310 Steel Backplate.  
  rect(ax, x0, y0, x1, y1, fc, ec, lw, ls, alpha, zorder), draw_2020(ax, x0, z0, label, fc, ec), build()
- `tools/v6_cabinet_wiring_sketch.py` (248) True-scale 500x500 mm Electronics Cabinet Layout with STRICT 3-Zone Isolation:  
  add_rect(ax, x0, y0, x1, y1, fc, ec, lw, ls, alpha, zorder), wire(ax, pts, color, lw, ls, label, zorder), build()
- `tools/v6_chain_clearance.py` (88) Clearance of the cable chain E14 (MHTNC 25 x 77, R75) and its printed supports over full X and Y travel (460 e  
  rr(a, b), rect_arc(q, c, zc, ro, ri), gap(q, w, xf, xm, c, zlow, w0, w1), centre(xf, xm, L), sweep(ax, xf, xm0, sgn, travel, L, zlow, w0, w1, groups, N)
- `tools/v6_chain_size_sketch.py` (78) Why the 25 x 38, R55 cable chain does not work for the X axis (sizes: docs/v6-cable-schedule.md).  
  chain(ax, x, w_in, w_out, y), ring(ax, x, y, d, colour, ec, ls), dim(ax, x0, x1, y, text, colour), small(ax, x, y), main(out)
- `tools/v6_error_budget.py` (92) V6 error budget (A6, part E of docs/v6-improvements.md): tool movement at 200 N, term by term.  
  springs(tool, items), screw(root, length), z_axis(tool, drop), x_axis(tool), y_axis(tool), beam(tool), joint(tool, k)
- `tools/v6_fluid_runs_sketch.py` (81) Plan-view sketch of the proposed coolant and air runs (D-451), from positions measured in Type_0_v6 v65.  
  box(ax, x0, x1, y0, y1, label, fc, ls, fs, ty), run(ax, pts, colour, ls), num(ax, x, y, n), main(out)
- `tools/v6_hanging_loop.py` (94) Hanging cable loop for the Y axis instead of a cable chain (D-547): shape, tightest bend and clearance over 46  
  shape(gap, L, EI, kg_m, guess), boxes(), nearest(X, Y, Z, names, Q), sweep(L, EI, dia, X, kg_m, sway), sketch(path)
- `tools/v6_inboard_enclosure_sketch.py` (219) True-scale 3-view sketch comparing the compact inboard gantry-slot enclosure  
  add_rect(ax, x0, y0, x1, y1, fc, ec, lw, ls, alpha, hatch, zorder), dim_h(ax, x0, x1, y, label, color, off, fs), dim_v(ax, x, y0, y1, label, color, off, fs), build()
- `tools/v6_monitor_console_sketch.py` (208) True-scale 3-view sketch of the 27-inch vertical (portrait) monitor (15 mm bezel)  
  add_rect(ax, x0, y0, x1, y1, fc, ec, lw, ls, alpha, zorder), dim_h(ax, x0, x1, y, label, color, off, fs), dim_v(ax, x, y0, y1, label, color, off, fs), build()
- `tools/v6_open_backplate_sketch.py` (237) True-Scale Sketch: Open-Backplate 3-Zone Electronics Standing Off ACP Upper Side Right (4mm).  
  rect(ax, x0, y0, x1, y1, fc, ec, lw, ls, alpha, zorder), wire(ax, pts, color, lw, ls, label, zorder), build()
- `tools/v6_pneumatics_sketch.py` (236) Pneumatic Schematic & Physical Layout for Type_0_v6 (Jianken JGL-80/2.2R24 ATC + Flood Coolant).  
  box(ax, x0, y0, x1, y1, fc, ec, lw, ls, alpha, zorder), line(ax, pts, color, lw, ls, zorder, label), arrow(ax, p0, p1, color, lw, zorder), build()
- `tools/v6_rack_mount_sketch.py` (267) True-Scale Concept Sketch: 19" Rack-Mount Slide-Out Electronics (3U DC + 4U AC/VFD)  
  rect(ax, x0, y0, x1, y1, fc, ec, lw, ls, alpha, zorder), build()
- `tools/v6_sealed_upper_bay_sketch.py` (376) True-Scale Concept Sketch: Sealed Upper Electronics Compartment (Part 1 Option 1)  
  rect(ax, x0, y0, x1, y1, fc, ec, lw, ls, alpha, zorder), draw_2020(ax, x0, z0, fc, ec, zorder), build()
- `tools/v6_slideout_options_sketch.py` (269) True-Scale Comparison Sketch: Slide-Out Backplate Options for Type_0_v6 Sealed Upper Cabinet.  
  rect(ax, x0, y0, x1, y1, fc, ec, lw, ls, alpha, zorder), build()
- `tools/v6_sump_sketch.py` (397) Type_0_v6 flood-coolant drip pan & 3-stage sump engineering sketch (D-397).  
  dim_h(ax, x0, x1, y, label, color, offset, fontsize), dim_v(ax, x, y0, y1, label, color, offset, fontsize, rot), draw_plan(ax), draw_side_section(ax), draw_sump_detail...
- `tools/v6_taller_roller_sketch.py` (56) Sketch for the owner: X roller wall and ends raised behind the Z plate (A5), to scale.  
  box(ax, a0, a1, z0, z1, c)
- `tools/v6_z_stiffness.py` (286) V6 Z plate and X roller stiffness (A5, A6): how far the tool moves at 200 N.  
  brick(a, b, c, E, nu), parts(mat, t, lid, up), joints(t, up), class Model, check_brick()
- `tools/v7_compare.py` (45) Price lines of v7C and v7G side by side, both against docs/bom.csv (v6.1). Changes nothing.  
  racking(h, t, length, e), lists(), main()
- `tools/v7_matrix.py` (30) Weighted matrix for the final v7: v7C, v7G and the final design with 14 sliding or 10 fixed tools. Seconds to   
  main()
- `tools/v7_options.py` (44) Picks the set of options that adds most to v7C under £5,500 (tries every set). Prices inc VAT, 26 Dec 2026.  
  main()
- `tools/v7c_access.py` (131) v7C: can a hand with its tool reach every service point (enclosure spec, section 6), with only the named panel  
  boxes(p, d, tool, via, flat), main()
- `tools/v7c_bed.py` (73) v7C bolted steel bed: how far the fixture plate moves under a cutting force, against the v6.1 machine.  
  tube(w, h, t), centre_deflection(p, i_end, i_mid, fixed), bed(t), main()
- `tools/v7c_bed_sketch.py` (50) Sketch of the v7C bed for the owner, from the model's own sizes (cad/v7c/bed_boxes.json) -> docs/v7c/bed_sketc  
  rect(ax, l, i, j, c, z)
- `tools/v7c_budget.py` (69) v7C budget: docs/bom.csv (v6.1, not changed) plus the changes in docs/v7c/budget.csv.  
  money(text), load(), check(bom, rows), main()
- `tools/v7c_cap_pallet_sketch.py` (81) Sketch for the owner: the 8-seat pallet for headset top caps -> docs/v7c/cap_pallet_sketch.png.  
  need(what, v, least), R(q, x0, x1, y0, y1, fc, k), O(q, x, y, d, fc, k), tx(q, x, y, s), note(q, p, t, s), dim(q, p, t, s, off)
- `tools/v7c_change.py` (78) v7C / final v7 (D-559, design section 8): tool change with the whole machine, on the solids. Changes nothing;   
  rides(q), main()
- `tools/v7c_check.py` (84) v7C, CAD task 9: every check of Type_0_v7C in one go. Changes nothing. Fusion must be open with the document l  
  whole(), order(rows), run(n)
- `tools/v7c_fasteners.py` (54) v7C, CAD task 8: does every screw in Type_0_v7C sit in a hole, reach a thread or nut and have a seat; is any j  
  main()
- `tools/v7c_keyboard_sketch.py` (105) Sketch for the owner: how a 75 % keyboard is held on the v7 fixture plate, setup by setup -> docs/v7c/keyboard  
  need(what, v, least), R(a, x0, x1, y0, y1, fc, k), B(a, w, d, fc, k), O(a, x, y, d, fc, k), tx(a, x, y, s), note(a, p, q, s), dim(a, p, q, s, off), plate(a), fixture(a...
- `tools/v7c_loops.py` (46) v7C: the two hanging cable loops of the Y axis (D-547) inside the narrower right cover (D-565): room and tight  
  main(f, quiet)
- `tools/v7c_nest.py` (82) Do the sheet and timber parts of v7C fit what the budget pays for? Prints one layout per sheet and per bar.  
  timber(), bars(parts, n, length, tries), place(parts, W, H, n, rng), nest(parts, W, H, n, tries)
- `tools/v7c_orders.py` (57) The final v7's orders: docs/bom.csv (v6.1, not changed) with the changes of docs/v7c/budget.csv, split into th  
  lines(), main()
- `tools/v7c_pallets_sketch.py` (101) Sketch for the owner: steel fixture plate, four pallet places, the Xindian H54L-8-88 vise on its own pallet ->  
  walls(what, *groups), R(ax, x0, x1, y0, y1, fc, k), O(ax, x, y, d, fc, k), tx(ax, x, y, s), dim(ax, p, q, s, off), note(ax, p, q, s)
- `tools/v7c_rollers_sketch.py` (54) Sketch of the v7C rollers for the owner, from the model's own sizes (cad/v7c/roller_boxes.json) -> docs/v7c/ro  
  rect(ax, y0, y1, z0, z1, c, k), part(ax, name, c, k), say(ax, text, at, to, ha)
- `tools/v7c_travel.py` (147) v7C, CAD task 9: does anything touch over the full travel? Boxes first (outside Fusion), then the few suspects  
  group(path, name, l), suspects(rows, as_), bellows(rows), area(G), pieces(rows), grid(w, n)
- `tools/z_plate_stiffness.py` (208) Z fixed plate stiffness (D-184): how far the tool moves because the plate bends.  
  grid(lo, hi, keys, step), element(a, b, E, nu, t), class Plate, check(), main()
- `tools/zplate_steel_steps.py` (38) Z plate in steel, for quoting (14 Dec 2026): the exported 12 mm plate with 3 or 8 added inside its front face.  
  slab(y0, y1)
<!-- /AUTO:scripts -->

## Where do I find…
<!-- AUTO:where -->
- V5 sizes (travel, rails, screws, rack) → `tools/v5_sizes.py:98`
- V5 beam section pick → `tools/v5_beam.py:77`
- V5 idea matrix weights → `tools/v5_matrix.py:60`
- V5 parts-list check (How made) → `tools/v5_parts_check.py:13`
- Y1 datums (axis X/Z, SEAT, BF12 centre) → `tools/fusion/v5_y1_place.py:13`
- Y1 1605 screw profile → `tools/fusion/v5_y1_place.py:27`
- Y1 placement entry → `tools/fusion/v5_y1_place.py:45`
- Task 4 check: skipped body names → `tools/fusion/v5_check_task4.py:7`
- Task 4 check entry → `tools/fusion/v5_check_task4.py:25`
- Mod X-Roller design: what is imported from Type_0_v6 → `tools/fusion/v6_mod_x_roller_import.py:32`
- BOM hook: generator list → `tools/bom_hook.py:14`
- V4 sizes → `tools/v4_sizes.py:66`
- V4 frame stiffness model → `tools/v4_frame_stiffness.py:248`
- Z plate FE model → `tools/z_plate_stiffness.py:62`
- Old assembly build / clash check → `cad/v2/assembly.py:380`
- Printed parts (PETG) → `cad/v2/printed_parts.py:14`
- Mod Y-Roller edge jigs: plate/hole table → `cad/v6/mod_y_roller_jigs.py:47`
- Mod Y-Roller edge jigs: fit check → `cad/v6/mod_y_roller_jigs.py:117`
- Mod X-Roller plates/holes/fasteners data → `cad/v6/mod_x_roller.py:49`
- Mod X-Roller edge jigs: per-jig table → `cad/v6/mod_x_roller_jigs.py:56`
- Mod X-Roller port into Type_0_v6: kept/hidden lists → `tools/fusion/v6_mod_x_roller_port.py:27`
- LinuxCNC joints (X, Y, Z) → `linuxcnc/type0/type0.ini:120`
- LinuxCNC HAL file list → `linuxcnc/type0/type0.ini:63`
- LinuxCNC Mesa board config → `linuxcnc/type0/type0.ini:53`
- Sim checks → `linuxcnc/type0/sim/test_sim.py:27`
<!-- /AUTO:where -->
- A decision → `docs/decisions.md`, search `D-NNN` (one line each; last used: see tasks README)
- Task state, budget line, branch → `docs/tasks/README.md` (rules at top, table under `## Tasks`)
- Current V5 model state, what is hidden, what is left → `docs/v5-model.md` `## Left for Task 4`
- V5 part list (PrintNC name → V5 part, how made) → `docs/v5-parts.md`
- V5 numbers → `docs/v5-sizes.md`; beam/price → `docs/price-check-v5.md`
- A price or vendor → `docs/bom.csv` columns `price_gbp,date_checked,link` (CRLF, `""` quotes)
- Cost by order → `docs/phase1-cost.md` (generated)
- Cable and hose runs (V6) → `docs/v6-cable-schedule.md`; every wire with pins, size, length → `docs/v6-wire-list.csv` (check: `tools/twin/wires.py`); wiring, pins, VFD → `docs/electrical.md`; LinuxCNC set-up → `docs/linuxcnc.md`
- Vendor CAD and drawings → `cad/vendor/README.md`, `cad/vendor/drawings/README.md`
- Supplier message drafts → `docs/supplier-messages.md`
- LinkedIn post drafts and screenshots → `docs/linkedin-post.md` (intro), `docs/linkedin-post-2026-12-02.md` (D-413 update), `docs/linkedin-post-2026-12-04-atc.md` (ATC update), `docs/linkedin-post-2026-12-08-atc-splash.md` (splash guards), `docs/linkedin-post-2026-12-12-renders.md` (film and renders), `docs/img/linkedin/`
- Printed parts and settings → `docs/printed-parts.md`
- Epoxy granite (V3/V4 history) → `docs/eg-*.md`, `docs/curing-heat.md`, `docs/v4-pour.md`

## Docs map (`docs/`; read only what a task names)
- **Final v7 (task 44):** `docs/superpowers/specs/2026-12-26-v7-final-design.md` (the design, D-559, approved); how it was found: `docs/v7-compare.md`; **orders: `docs/v7c/orders.md` (from `tools/v7c_orders.py`)**; numbers: `tools/twin/v7_final.py`, bolted joints `tools/twin/v7_joints.py`, `tools/v7_matrix.py`, `tools/v7_options.py`.
- **Live:** `must-verify.md` (what must be proved before each order, D-511), `decisions.md`, `bom.csv` (+ generated `bom.md`, `phase1-*`, `wave1-order-sheet.md`),
  `requirements.md`, `owner-todo.txt`, `open-questions.md`, `design-issues.md`, `spec-gaps.md`,
  `v5-*.md` (idea-matrix, sizes, parts, model), `price-check-v5.md`, `printnc-assessment.md`, `cnc-course-review.md`, `cnc-books-review.md` (Kief and Overby books: window, taper, commissioning notes), `printnc-community-review.md`, `v6-improvements.md` (ranked list), `cad-check-list.md` (run on every CAD change: thin walls, holes, motion), `run-up-to-order.md` (order of work to 15 Jan 2027; purchase order review and just-in-time draft), `tooling-list.md` (workholding and cutting tools, preliminary, not priced), `commissioning-timeline.md` (dated plan 16 Dec 2026 to commissioning, exams blocked out, critical path), `pre-order-audit-2026-12-24.md` (110 checked findings on BOM, waves, CAD, wiring and LinuxCNC; owner questions; bench cutting plan), `v6-part-a-checks.md` (Z plate sum, taller roller, error budget, hose, A10 to A12, prices 14 Dec), `v6-night-check-2026-12-14.md` (measured rail gaps, Z screw, Z plate), `knowledge/` (its 8 source reports),
  `feedback-discord-2026-11-2*.md`, `supplier-messages.md`, `electrical.md`, `linuxcnc.md`,
  `printed-parts.md`, `phase1-schedule.md`.
- **V4 (frozen, D-324; RFQ on hold):** `v4-*.md`, `price-check-v4.md`, `task28-folds-and-footprint.md`.
- **Price checks for the owner's browser:** `price-check-task-11..19.md` (one per run; the first ten are in `docs/archive/price-checks/`), `cad-download-task.md`.
- **History (fixed gantry, V3 tub, ATC wheel):** `v2-design.md`, `assembly*.md`, `layout.md`,
  `eg-*.md`, `aggregates.md`, `epoxy-options.md`, `atc-wheel.md`, `rear-atc-reach.md`,
  `market-2op-mills.md` (ideas from the TRAK 2OP, Haas, Brother, Datron; nothing decided), `machine-assessment.md`, `beam-*.md`, `steel-*.md`, `moving-gantry-sketch.md`, `task22-*.md`,
  `z-*.md`, `portal-relocation.md`, `simplification-options.md`, `scale-down-options.md`,
  `review-*.md`, `video-notes-eg-base.md`, `cad-cleanup-owner-items.md`, `open-items-sketch.md`.

## Conventions & gotchas
- Units mm. V5 model coordinates are PrintNC's (Y1 screw axis X -377.5, Z 210 roller centre);
  `docs/v5-model.md` `## Origin` says where the world origin goes.
- Every decision gets the next D-number in `docs/decisions.md` and the tasks README rule line.
- Prices only from a live page (curl, never the browser) or the owner, with the date. No eBay.
- `docs/bom.csv`: CRLF, CSV-escaped quotes; edit it, never the generated files.
- Real parts only: vendor STEP from `cad/vendor/`; if missing, stop and ask the owner.
- Fusion: occurrence transforms on some imports do not hold (DFU1605): a Move feature places it.
  Hide replaced PrintNC parts, do not delete them. Re-running `v5_y1_place.py` resets transforms and rebuilds the parts built at the axis height when `SEAT` changes.
- `SEAT = 3` in `v5_y1_place.py` must match user parameter `YRailSeat` (joints Rigid 2/202 lift PrintNC's rails). A new occurrence's `transform2` set in its creating call does not hold: pass the matrix at creation. DFU1605 occurrence transforms never hold (Move feature on Y1, copied bodies on Y2).
- Fusion: a Move feature made from the root applies its matrix in WORLD space, even on a nested
  component's bodies: use `M_world * W^-1` (see `tools/fusion/v6_dfu1605_swap.py`).
- Fusion: STEP exported from an unsaved scratch document is always in CM (display units do not
  change it); rewrite with `python tools/step_to_mm.py <files>`. `design.unitsManager` has no
  settable distanceDisplayUnits (use `fusionUnitsManager`). A script that raises after closing a
  scratch doc leaves another open doc active: re-activate the source doc in `finally`.
- Windows: set `PYTHONUTF8=1` (bash) or `$env:PYTHONUTF8=1` (PowerShell); use `encoding="utf-8"` in new scripts.
- The two untracked `*.step` files in the root and `cad/v2/` are the owner's: do not commit them.
- Do not merge branch `claude/awesome-ramanujan-by9kds` (old design).
