# Task 36: Blender 5.3 renders of the V6 machine (Blender MCP, DLSS viewport)

**Plan:** `docs/superpowers/plans/2026-12-11-blender-renders.md` (blockers, owner questions, 4 tasks).
**Read only:** the plan. Scripts it creates: `tools/step_to_gltf.py`, `tools/blender/render_setup.py`, `tools/blender/render_views.py`.

## Log
- 11 Dec 2026 (80th session): plan written. Blocked: Blender MCP not connected to Claude; Fusion MCP did not start.
- 11 Dec 2026 (81st session): Fusion MCP up. `Type_0_v6` (saved, mm) exported to `cad/v6/render/Type_0_v6.step` (117 MB, 595 occurrences, 1,630 bodies). `tools/step_to_gltf.py` (OCP XDE → glb, tol 0.05 mm / 0.2 rad): 370 mesh nodes, 358 named, bbox 1250 × 1000 × 1609 mm, 35 s, PASS. Bodies hidden in Fusion are left out of the STEP (e.g. `XFrame` tubing, `Shaft`); 106 hidden occurrences listed in `cad/v6/render/fusion_hidden.json` to hide in Blender. Bench is 1220 × 1000 (D-402), not 1220 × 1220. Blender: the MCP extension is installed but not enabled (userpref has only auto_reload); owner enabling it; Cycles device is CUDA, OptiX needed.
