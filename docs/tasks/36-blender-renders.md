# Task 36: Blender 5.3 renders of the V6 machine (Blender MCP, DLSS viewport)

**Plan:** `docs/superpowers/plans/2026-12-11-blender-renders.md` (blockers, owner questions, 4 tasks).
**Read only:** the plan. Scripts it creates: `tools/step_to_gltf.py`, `tools/blender/render_setup.py`, `tools/blender/render_views.py`.

## Log
- 11 Dec 2026 (80th session): plan written. Blocked: Blender MCP not connected to Claude; Fusion MCP did not start.
- 11 Dec 2026 (81st session): Fusion MCP up. `Type_0_v6` (saved, mm) exported to `cad/v6/render/Type_0_v6.step` (117 MB, 595 occurrences, 1,630 bodies). `tools/step_to_gltf.py` (OCP XDE → glb, tol 0.05 mm / 0.2 rad): 370 mesh nodes, 358 named, bbox 1250 × 1000 × 1609 mm, 35 s, PASS. Bodies hidden in Fusion are left out of the STEP (e.g. `XFrame` tubing, `Shaft`); 106 hidden occurrences listed in `cad/v6/render/fusion_hidden.json` to hide in Blender. Bench is 1220 × 1000 (D-402), not 1220 × 1220. Blender: the MCP extension is installed but not enabled (userpref has only auto_reload); owner enabling it; Cycles device is CUDA, OptiX needed.
- 11 Dec 2026 (81st session, cont.): Blender 5.3.1 via the MCP bridge. Cycles device switched CUDA → OptiX (RTX 3080). `preview_denoiser` offers `AUTO, OPTIX, OPENIMAGEDENOISE, DLSS`: **DLSS set** for the rendered viewport; finals use `OPTIX`. glb import 9 s, 370 meshes, bbox matches Fusion. Hidden Fusion parts are already absent from the STEP (103/106). Materials by part name (D-397/D-404/D-407: clear PC only on the French doors; white ACP elsewhere; RAL 7016 frame; 6061, 304SS, PETG, plywood, granite EG). Views changed from the plan (owner defaults otherwise): the ATC rack sits behind the opaque rear ACP and the roof is opaque, so "rear shows ATC" and "top" became `machine` (enclosure hidden) and `closeup` (spindle + ATC, enclosure hidden). Renders (256 spp, ~5–6 s each): `docs/img/renders/v6_hero_open.png`, `v6_hero_closed.png`, `v6_rear.png`, `v6_machine.png`, `v6_closeup.png`. `.blend` saved to `cad/v6/render/Type_0_v6_render.blend` (gitignored).
- Gotchas: in Blender 5.3 never change `hide_viewport` while iterating `collection.all_objects` (crashes Blender: copy with `list()` first). Each MCP call is a fresh namespace: `exec` both scripts every call. The MCP add-on and Online access are lost if Blender crashes before preferences are saved.
- 11 Dec 2026 (81st session, cont.): motion clip `docs/img/renders/v6_machine_moving.mp4` from `tools/blender/animate.py` + `render_animation()`; ~3.4 s/frame at 128 spp. Animation renders run longer than the MCP's 5 min timeout: start, then count the PNGs from the shell. Encode with `/c/ffmpeg/bin/ffmpeg`.

## Round 2 brief (owner, 11 Dec 2026): not started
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
