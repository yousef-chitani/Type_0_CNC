# Task 36: Blender 5.3 renders of the V6 machine (Blender MCP, DLSS viewport)

**Plan:** `docs/superpowers/plans/2026-12-11-blender-renders.md` (blockers, owner questions, 4 tasks).
**Read only:** the plan. Scripts it creates: `tools/step_to_gltf.py`, `tools/blender/render_setup.py`, `tools/blender/render_views.py`.

## Log
- 11 Dec 2026 (80th session): plan written. Blocked: Blender MCP not connected to Claude; Fusion MCP did not start.
- 11 Dec 2026 (81st session): Fusion MCP up. `Type_0_v6` (saved, mm) exported to `cad/v6/render/Type_0_v6.step` (117 MB, 595 occurrences, 1,630 bodies). `tools/step_to_gltf.py` (OCP XDE → glb, tol 0.05 mm / 0.2 rad): 370 mesh nodes, 358 named, bbox 1250 × 1000 × 1609 mm, 35 s, PASS. Bodies hidden in Fusion are left out of the STEP (e.g. `XFrame` tubing, `Shaft`); 106 hidden occurrences listed in `cad/v6/render/fusion_hidden.json` to hide in Blender. Bench is 1220 × 1000 (D-402), not 1220 × 1220. Blender: the MCP extension is installed but not enabled (userpref has only auto_reload); owner enabling it; Cycles device is CUDA, OptiX needed.
- 11 Dec 2026 (81st session, cont.): Blender 5.3.1 via the MCP bridge. Cycles device switched CUDA → OptiX (RTX 3080). `preview_denoiser` offers `AUTO, OPTIX, OPENIMAGEDENOISE, DLSS`: **DLSS set** for the rendered viewport; finals use `OPTIX`. glb import 9 s, 370 meshes, bbox matches Fusion. Hidden Fusion parts are already absent from the STEP (103/106). Materials by part name (D-397/D-404/D-407: clear PC only on the French doors; white ACP elsewhere; RAL 7016 frame; 6061, 304SS, PETG, plywood, granite EG). Views changed from the plan (owner defaults otherwise): the ATC rack sits behind the opaque rear ACP and the roof is opaque, so "rear shows ATC" and "top" became `machine` (enclosure hidden) and `closeup` (spindle + ATC, enclosure hidden). Renders (256 spp, ~5–6 s each): `docs/img/renders/v6_hero_open.png`, `v6_hero_closed.png`, `v6_rear.png`, `v6_machine.png`, `v6_closeup.png`. `.blend` saved to `cad/v6/render/Type_0_v6_render.blend` (gitignored).
- Gotchas: in Blender 5.3 never change `hide_viewport` while iterating `collection.all_objects` (crashes Blender: copy with `list()` first). Each MCP call is a fresh namespace: `exec` both scripts every call. The MCP add-on and Online access are lost if Blender crashes before preferences are saved.
- 11 Dec 2026 (81st session, cont.): motion clip `docs/img/renders/v6_machine_moving.mp4` from `tools/blender/animate.py` + `render_animation()`; ~3.4 s/frame at 128 spp. Animation renders run longer than the MCP's 5 min timeout: start, then count the PNGs from the shell. Encode with `/c/ffmpeg/bin/ffmpeg`.

## Round 2 brief (owner, 11 Dec 2026): steps 1-4 and 6 done, waiting for the owner's OK on the check stills
The owner saw round 1 and said: "the scene is very very bright", do improvements 1, 2, 3 and 5, more camera angles, **render some stills to check first**, look into a tool change.

**Order**
1. **Lighting (1).** Much darker. Now: area lights 2200/700/1500/900 W, world 0.35, floor albedo 0.35, exposure -0.4 (`add_lights`, `setup_cycles` in `tools/blender/render_setup.py`). Dark backdrop and floor, soft side light, reflections from an HDRI (look for the ones bundled with Blender first; ask before downloading any). Target: white ACP not clipped, the RAL 7016 frame reads as dark anthracite.
2. **Surfaces (2).** Cycles Bevel node (about 0.3-0.5 mm) in the materials, not bevel modifiers; plywood grain; brushed/milled metal by object coordinates (the glb has no useful UVs, not checked).
3. **Cameras (3 + more angles).** Lower angles, 70-85 mm, slight depth of field. Suggested: low front hero, straight front through the open doors, gantry side, spindle macro, rear drive side, ATC rack, top-down of the machine without the enclosure.
4. **Send the owner check stills (50 %, 64 samples) and wait for the OK** before any finals or animation.
5. **Motion (5).** Turning ballscrews (X, Y 5 mm lead, Z 4 mm, D-414) and spindle, motion blur, slow orbit, constant feed with fast rapids. Only the holder/nose and couplings will show rotation.
6. **Tool change: study, then report before animating.** Read `grep -n "D-423" docs/decisions.md` for the rack and its travel, and check strokes in Fusion (read-only, never save). From the glb at the modelled pose (mm): node `ATC Assembly (14-Tool Sliding)` has `ATC Fixed` (rails Y 326..676), `ATC Moving Carriage` (18 parts, Y 494..636, Z 140..258, 14 ISO20 holders) and `ATC Covers` (curtain door). Spindle axis X -235, Y 441, nose Z 382 with Z at the top. Not checked: rack stroke, whether the spindle reaches each pocket in X/Y/Z, clearance to the top cover and curtain, how the curtain opens. If the modelled travel cannot do it, tell the owner; do not fake it.

**Gotchas**
- Open `cad/v6/render/Type_0_v6_render.blend` (saved, animated, at frame 1) instead of re-importing: each glb import prints about 15k tokens of log through the MCP. `run()` skips the import when the collection is there.
- `add_cameras` fits to the current pose: `frame_set(1)` before `run()`. `set_view` hides/shows by name; any new view needs its own rule there and in `VIEWS`.
- Each MCP call is a fresh namespace: `exec` the scripts every time. Never change visibility while iterating `all_objects` without `list()` (crashes Blender). MCP calls time out at 5 min: start animations, then count PNGs from the shell. `animate()` raises if a moving mesh sits under another moving mesh.
- Blender's Online access and MCP add-on must be on (port 9876). The owner declined screen control of Blender.
- The vice, stock and cutter (improvement 4) were **not** asked for.

### Tool-change study (11 Dec 2026, 82nd session; Fusion `Type_0_v6` read-only on transient copies, gantry collision check on the glb)
| Check | Result |
|---|---|
| Rack stroke | **150.3 mm**: the front HGH15CA seals meet the printed front stops (Y 344). D-392 said 168, D-422/D-423 text says 150 to 168. |
| Pockets, rack out | front row Y 362.7, rear row Y 427.7; X -168 to +168 |
| Spindle reach | X -235 to about +223, Y up to 441.5 (rearmost; Y blocks hit the BF12 risers within 1.5 mm more), Z needs 200.4 of 220 (corrected 12 Dec; was 169, measured to the wrong nose) |
| Leaving the fork sideways | the holder must move **14.5 mm** out before it can be lifted |
| **Front row (7 tools)** | opens to the front (-Y): **works**, no clash with gantry, covers or rack at X -168, -56, 0, 168 |
| **Rear row (7 tools)** | opens to the rear (+Y): only **13.8 mm** to the Y limit, 0.7 short and **no margin**: does not work as modelled. **Also (corrected 12 Dec):** the coolant ring hits the ATC top cover, see "Seat height corrected" |
| Rack sliding out | no clash except the curtain (soft, meant to be pushed); holder tops Z 258, 1 mm under the curtain strip (Z 259) |
| Bent rack sheet | holders, and tools up to Ø38, leave it clear |
- Likely fix (owner's call, not modelled): front stop pads 5 mm shorter (Y 344 to 339, printed part) gives about 155 stroke and 18.8 mm for the rear row; the CY3B10 slider still has 20 mm spare to the front nut.
- Clip proposal: one **front-row** change (drop one tool, take another). The curtain is soft and cannot honestly be animated as a rigid part: ask the owner whether to hide it.
- `animate.py` bug found: `M5x20 (9)` (Z 117 to 142) holds the **fixed** Y chain end, it must not move with the gantry.

### Round 2 check stills (12 Dec 2026, 82nd session)
- 10 views in `cad/v6/render/r2_check/` (local, gitignored): hero_low, front_open, hero_closed, rear, machine, gantry_side, gantry_rear, spindle, atc_rack (rack out 150 mm, curtain hidden), top. 50 %, 64 samples, 1 to 2 s each.
- Light: about 5300 W of area lights became about 400 W, plus Blender's bundled `studio.exr` at 0.16 for reflections; the camera sees a near-black backdrop, and the floor fades into it. A small light stands in for the N03 LED bar.
- Measured (sRGB 0 to 255): rear white ACP mean 170, max 206; RAL 7016 tube mean (51, 59, 62); at most 0.17 % of any picture at 250 or above.
- Materials: rendered 0.4 mm edge bevels, plywood grain and plies, brushed and milled metal. Coloured CAD parts were metallic (glTF default): now plastic. HMI flat panels set to white ACP like the rest (D-407), they were bare metal in the CAD.
- MCP: every call that renders loses its reply (5 min timeout) even when queued on a timer, but the renders finish: count the PNGs from the shell. `animate()` must have run before `run()` (working views use frame 62).
- **Left:** owner's OK on the stills, then finals (256 spp, 100 %) to `docs/img/renders/`, the motion clip (step 5) and a front-row tool-change clip. Round 1 images still in `docs/img/renders/`.

## Round 2 finish (owner's answers, 12 Dec 2026): DONE 12 Dec 2026, 83rd session
Lighting and framing are **approved**. Clips: hide the curtain, front-row change only, no front-stop change in Fusion.
1. **Plywood** (`_plywood()` in `tools/blender/render_setup.py`): now straight, high-contrast stripes, reads as solid oak. The real stock is B&Q hardwood plywood BB/CC: T05 18 mm (bench top 2 layers = 36 mm, shelf) and T06 12 mm (side and back panels). Make the faces rotary-cut veneer: broad, irregular, low contrast. Plies only on cut edges, and today they show on every Y-facing face: check they suit 2 x 18 mm and 12 mm. B&Q answers curl with **503** (2 tries, 12 Dec): retry slowly, never the browser; if still blocked, tell the owner the colour is a guess.
2. Send the owner **one new still of the bench** for the wood. No new OK needed for light or framing.
3. **Final stills:** `render_stills(r"D:/Repos/Type_0_CNC/docs/img/renders", samples=256, percent=100, prefix="v6_")` (10 views). Round 1 files with other names (`v6_hero_open.png`, `v6_closeup.png`) are then out of date.
4. **Motion clip** (step 5 of the brief): turning screws and spindle, motion blur, slow orbit, constant feed with fast rapids. View `machine`; 24 fps.
5. **Front-row tool-change clip.** Animated rack needed (`set_rack` is a static pose; carriage chain plus `RACK_FASTENERS`, 0 to -150 mm in Y). Curtain hidden. Offsets from the modelled pose (mm): pocket X = px + 235 with px in -168..168 step 56; pocket Y = -78.5; fork exit = 15 more towards -Y; Z engaged -200.4 (the -168.6 first written here was wrong, see "Seat height corrected"). Order: rack out; spindle with tool down in front of an empty pocket; +Y 15 into the fork; Z up at least 60; X to the next pocket; Z down on the taper; -Y 15 out; Z to the top; rack in. The carried holders must follow the spindle, then the rack. No cutters are modelled.
6. Handover, commit (`-c user.name=Claude -c user.email=noreply@anthropic.com`), push.

**Later improvement (owner would like it):** cloth simulation of the soft ATC curtain in the tool-change clip.
**Drawer fronts stay black** in the renders: the owner will paint the 12 mm ply black (D-432). The other bench ply gets clear gloss yacht varnish (BOM T13): use that sheen for the plywood.

### Round 2 finish, log (12 Dec 2026, 83rd session)
- Plywood: `_ply_attributes()` sorts coplanar patches: exactly 12, 18 or 36 mm thick along an axis = cut edge, the rest veneer. Plies follow 3.2 mm cores (B&Q states that for another 18 mm hardwood ply, not for T05/T06) with a seam at 18 mm in the 36 mm top. Grain on the top runs along Y: the 1220 side comes across the 2440 sheet.
- B&Q and its trade site: curl 503 each time (12 Dec). Colour and ply count are a guess until someone looks at the real sheet.
- Clips: `animate.py` rig of empties with Child Of constraints (`clear_clip()` removes it); screws turn by travel / lead (5, 5, 4 mm). Tool change: pocket 3 from the left returned, pocket 7 taken, order as in item 5. Checked on frames of every step.
- **Render clips with `tools/blender/render_clip.py` (headless), not over the MCP.** Rebuilding the scene under a live Cycles viewport hung Blender. Cycles "persistent data" left parts unlit on some frames: keep it off.
- To redo a still: `animate(); run(); render_stills(...)`.

### Seat height corrected (12 Dec 2026, 83rd session, after the owner's review)
- The spindle STEP comes with **its own ISO20 holder and nut** (part `... iso  10`, Z 381.8 to 413.8). It had been taken for the spindle nose, so the clips showed a tool in an "empty" spindle and rack tools stuck under it. The bare nose is the housing face, **Z 413.8**. Both clips now hide that holder (`no_own_tool`) and seat a rack holder in its place; the stills keep it, as the fitted tool.
- Seat: Z **-200.4** (nose 0.25 above the forks, 1.2 above the holder's flange face). Checked by mesh overlap on 30 frames of the clip and at all 14 pockets, rack out, curtain left out.
- **Forks are 0.95 mm higher than the flange face** (fork top Z 213.15, flange face 212.2). In the spindle STEP the flange sits flush on the 72 mm wide nose; if the real one does too, the nose lands on the forks first. Check against the real spindle and holder before the forks are made.
- **Front 7 pockets: clear.** **Rear 7: second clash.** With the spindle down on a rear tool the coolant ring (bottom Z 262.4, reaching Y 489) is 5.6 mm below the top of the fixed ATC top cover (Z 268, front edge Y 485): about 4 mm into it when seated, about 18 mm after backing out of the fork. Front stops 5 mm shorter do not cure this.
- **Top-cover side bolts hit the gantry:** the M5x16 bolts end at X +-332, the Y roller inner sideplates start at X +-325: 7 mm overlap at Z 246 to 256, also at home. The sideplates also touch the splash shield's outer face (X +-325.0, no gap).
- Render time: path tracing is 90 % of a frame. Clips now use 48 samples, threshold 0.02, 6 bounces: 9.2 to about 4 s a frame (tool), 4.5 to 2.7 s (motion). Flicker between seeds 1.50 against 1.23 (of 255). Persistent data, PNG compression, tiling, bevel samples and two parallel renders gave little or nothing. Stills unchanged (256 samples).

### One-shot film (12 Dec 2026, 83rd session)
- Owner's storyboard: hero closed, doors open on the way to hero open, front open, tool change, out to hero closed. `film_clip()`: 30 s, 720 frames, one 75 mm lens, no cuts. Camera stops are the `clip_film` and `film_*` views, joined as arcs round the machine.
- The tool camera looks straight in: the one of `clip_tool` would be blocked by the door frame. Exposure rises 0.8 EV inside, where the enclosure shades the rack.
- Not real: curtain hidden all the way; the bellows are one rigid part, so the gantry ends pass through them.
