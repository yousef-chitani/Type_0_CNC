# Blender 5.3 renders of the V6 machine: implementation plan (task 36)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Still renders of the V6 machine (`Type_0_v6`) made in Blender 5.3 through the Blender MCP, with DLSS as the rendered-viewport denoiser.

**Architecture:** The geometry comes only from `Type_0_v6` (Fusion), exported once, converted to a format Blender imports with part names and colours kept, then set up and rendered in Blender by repo scripts that the MCP runs (pasted code, like `tools/fusion/*.py`). Cycles on the RTX 3080: DLSS in the rendered viewport (owner's instruction), the normal denoiser for F12 finals.

**Tech Stack:** Blender 5.3 + Blender Lab MCP add-on 1.0.3, Cycles (OptiX), Python 3.13 + CadQuery (STEP → glTF), Fusion `Type_0_v6` via the Fusion MCP.

**Spec:** the owner's request of 11 Dec 2026 (80th session): "make renders in blender 5.3 of the machine using the MCP, use DLSS denoising in the rendered viewport if you use it". No separate design doc; the owner questions below stand in for one.

## Blockers (clear these first; both are the owner's)
1. **The Blender MCP is not connected to Claude.** The Blender side is installed and enabled, but no Claude-side MCP server is configured (no `mcpServers` entry in `~/.claude.json`, the project or the desktop config), and on 11 Dec nothing was listening on port 9876 although `blender.exe` was running. The connect instructions are on https://www.blender.org/lab/mcp-server/ (403 to curl and to the fetch tool, so not read). Owner: open that page, add the client it names to Claude Code, in Blender 5.3 tick *Preferences → System → Online access* (the add-on refuses to start without it) and start the server (*Start MCP Bridge Server* in the add-on preferences), then start a new session.
2. **The Fusion MCP did not start** on 11 Dec, and `Type_0_v6` is only in Fusion (not in git, often unsaved). Task 2 needs it, or the owner exports the STEP by hand (Task 2, step 1).

## Owner questions (ask before Task 3; recommended default first)
1. **Views:** 4 — front three-quarter (hero), rear three-quarter (ATC rack), top, close-up of spindle + ATC. Alternative: hero only.
2. **Resolution:** 1920 × 1080 PNG. Alternative: 3840 × 2160.
3. **Enclosure:** PC panels shown as clear glass with the French doors open in the hero; one extra hero with doors closed. Alternative: enclosure hidden.
4. **Bench:** included in the hero views, hidden in the close-up.
5. **Where outputs go:** PNGs in `docs/img/renders/` (in git); `.blend` and the glTF in `cad/v6/render/` but **not** in git (add to `.gitignore`; size). Alternative: `.blend` in git.
6. **Which image is the deliverable:** F12 Cycles render with the OpenImageDenoise/OptiX denoiser (finals), DLSS only in the rendered viewport for look-dev and quick viewport captures. Alternative: viewport captures (DLSS) as the deliverables.

## Global Constraints
- Geometry: an export of `Type_0_v6` only. Never `cad/v2` (old design), never the per-part JLC STEPs assembled by hand, never boxes or guessed shapes (CLAUDE.md "No stand-ins").
- Fusion: never save documents. STEP from an unsaved document comes out in **cm**: run `python tools/step_to_mm.py <file>`.
- Units in Blender: metres, scale so that 1 mm in Fusion = 0.001 m.
- DLSS: chosen from the enum Blender 5.3 offers at run time, never a hard-coded key. If no DLSS item exists, stop and report; do not fall back silently.
- Blender MCP code: set a dict `result`; for a long job define `check_is_finished()` (returns the final dict, or `None` while busy; deferred up to 60 min). `sys.exit`, `wm.quit_blender`, `wm.read_factory_*`, `wm.read_userpref` are blocked. Interactive (UI) Blender only for deferred replies.
- No raw-socket or computer-use workaround for the MCP unless the owner approves it.

## Review Focus
1. **Scale wrong by 10** (cm STEP): the base must measure `650 × 708.8` mm, the enclosure `1080 × 950 × 820`, the bench `1220 × 1220` — checked in Task 2 and Task 3.
2. **Names lost on import** (`Part.001` everywhere): materials are assigned by name, so Task 2's test asserts named parts survive.
3. **Faceted curves** (rails, ballscrews, spindle): glTF tessellation tolerance pinned in Task 2; checked by eye on the close-up.
4. **DLSS missing or GPU not on OptiX**: the viewport silently uses another denoiser; Task 3's check reads the setting back.
5. **A render over the MCP times out or blocks Blender**: Task 4 uses `INVOKE_DEFAULT` + `check_is_finished`, never a blocking `EXEC_DEFAULT` render.

## Files
- Create `tools/step_to_gltf.py` — STEP → glTF (CadQuery), names and colours kept. Runs with `python`.
- Create `tools/blender/render_setup.py` — scene, units, materials, lights, cameras, Cycles + DLSS viewport. Runs inside Blender via the MCP.
- Create `tools/blender/render_views.py` — F12 renders of each camera to PNG, deferred. Runs inside Blender via the MCP.
- Create `cad/v6/render/` (local only, gitignored) and `docs/img/renders/` (PNGs, in git).
- Modify `.gitignore`, `docs/tasks/README.md` (row 36), `.claude/CODEMAP.md` (`python tools/codemap.py`; add folder note for `tools/blender/` in `tools/codemap.py`).

---

### Task 1: Connect and probe Blender 5.3 (no files)

- [ ] **Step 1:** Check the Blender MCP tools are listed in the session. If not, stop: Blocker 1.
- [ ] **Step 2:** Run through the MCP and record the answers in the task log (`docs/tasks/36-blender-renders.md`):
  - `bpy.app.version_string` (expect 5.3.x).
  - Importers: which of `bpy.ops.wm.stl_import`, `wm.obj_import`, `import_scene.gltf`, `import_scene.fbx`, `wm.usd_import` exist, and any STEP importer (expected none built in).
  - Cycles devices: `bpy.context.preferences.addons['cycles'].preferences` → `compute_device_type` and the device list after `get_devices()`; expect `OPTIX` with the RTX 3080.
  - Viewport denoiser items: `[ (i.identifier, i.name) for i in bpy.types.CyclesRenderSettings.bl_rna.properties['preview_denoiser'].enum_items ]`, and the same for `denoiser`.
- [ ] **Step 3:** If no item's identifier or name contains `DLSS`, stop and tell the owner (driver 621.47 on the RTX 3080 is recorded below).

### Task 2: Geometry from `Type_0_v6` into Blender

**Interfaces:**
- Produces: `cad/v6/render/Type_0_v6.step` (mm), `cad/v6/render/Type_0_v6.glb`; `convert(step: Path, out: Path, tol_mm: float = 0.05, ang_tol: float = 0.2) -> dict` with keys `parts: int`, `named: int`, `bbox_mm: tuple[float, float, float]`.

- [ ] **Step 1: Export.** With `Type_0_v6` open and active in Fusion (owner confirms it is the current state), export the whole design as STEP to `cad/v6/render/Type_0_v6.step` through `fusion_mcp_execute` (`exportManager.createSTEPExportOptions` on the root component; do not save). Without the Fusion MCP, the owner exports it by hand (*File → Export → STEP*). Then `python tools/step_to_mm.py cad/v6/render/Type_0_v6.step`.
- [ ] **Step 2: Test first.** In `tools/step_to_gltf.py`, a `--check` mode that asserts on the converted file: `parts > 100`, `named / parts > 0.9`, every `bbox_mm` side between 500 and 2000 (catches ×10). Run it before `convert` exists: expect it to fail.
- [ ] **Step 3: Implement `convert`.** `cadquery.importers.importStep` loses the assembly tree, so read with OCP `STEPCAFControl_Reader` into an XDE document (names + colours), mesh with `BRepMesh_IncrementalMesh(shape, tol_mm, False, ang_tol)`, write with `RWGltf_CafWriter` (binary). Run `python tools/step_to_gltf.py cad/v6/render/Type_0_v6.step cad/v6/render/Type_0_v6.glb --check`: expect PASS and the printed counts.
- [ ] **Step 4: Import and measure in Blender** (MCP): `import_scene.gltf`, then report the world-space size of the objects whose names hold the EG base, the enclosure frame and the bench. Expect `650 × 708.8`, `1080 × 950 × 820`, `1220 × 1220` mm (±1). If the glTF route fails Step 3 or 4, try Fusion's own mesh export (check which formats `adsk.fusion.ExportManager` offers: OBJ/FBX/USD) and re-run Step 4; record which route won.
- [ ] **Step 5: Commit** `tools/step_to_gltf.py`, `.gitignore` (`cad/v6/render/`), the task log.

### Task 3: Scene setup with DLSS in the rendered viewport

**Interfaces:**
- Consumes: the imported scene from Task 2.
- Produces in `tools/blender/render_setup.py`: `pick_dlss() -> str` (the enum identifier, raises `RuntimeError` if none), `setup_cycles(samples: int = 512) -> dict`, `assign_materials(rules: list[tuple[str, str]]) -> dict` (name substring → material; returns unmatched count), `add_lights() -> None`, `add_cameras(views: dict[str, dict]) -> list[str]`, `run() -> dict` (the MCP `result`).

- [ ] **Step 1: Check first.** `run()` ends with a read-back dict: `engine == 'CYCLES'`, `device == 'GPU'`, `use_preview_denoising is True`, `preview_denoiser` == `pick_dlss()`, every 3D-view area in `shading.type == 'RENDERED'`, one camera per view from the owner's answer 1, `unmatched` materials listed. Run the empty script via the MCP: expect the read-back to fail.
- [ ] **Step 2: Implement.** Units metric, scale 0.001 m per mm (Task 2). Cycles GPU on OptiX (preferences: confirm with the owner before changing them). Viewport: `scene.cycles.use_preview_denoising = True`, `scene.cycles.preview_denoiser = pick_dlss()`, all 3D views set to Rendered. Finals: `scene.cycles.use_denoising = True`, `scene.cycles.denoiser` per owner answer 6. Materials by name: steel tubes painted (owner colour, default RAL 7016 grey), machined aluminium (satin), EG base (dark granite, rough), rails/ballscrews (polished steel), PC panels (clear, thin glass), printed PETG (owner colour, default black), timber bench (plywood). Lights: sky texture + 3-point area lights. Cameras per answer 1 at 50 mm lens, filmic/AgX view transform.
- [ ] **Step 3:** Run via the MCP: expect the read-back to pass. Take a viewport screenshot (MCP or `bpy.ops.screen.screenshot` to `cad/v6/render/viewport_dlss.png`) and show it to the owner: look and DLSS approved, or adjust.
- [ ] **Step 4: Commit** `tools/blender/render_setup.py`.

### Task 4: Final renders

**Interfaces:**
- Consumes: cameras from Task 3 (`add_cameras` names).
- Produces in `tools/blender/render_views.py`: `render(camera: str, out: Path) -> None` starting `bpy.ops.render.render('INVOKE_DEFAULT', write_still=True)` with `check_is_finished()` returning `{"file": str, "seconds": float}` once the `render_complete` handler fired and the PNG exists.

- [ ] **Step 1:** Render the hero camera to `docs/img/renders/v6_hero.png` via the MCP; expect the deferred reply with the file and time. Check the PNG by eye (scale, names→materials, faceting, noise).
- [ ] **Step 2:** Render the other views one call each (one deferred job at a time).
- [ ] **Step 3:** Save the `.blend` to `cad/v6/render/Type_0_v6_render.blend` (Blender file, not the Fusion document).
- [ ] **Step 4: Commit** the script and the PNGs; update `docs/tasks/README.md` row 36, `python tools/codemap.py` then `--check`; hand over (CLAUDE.md).

---

## Already known (don't re-investigate)
- Blender 5.3 and 5.1 installed under `C:\Program Files\Blender Foundation\`. MCP add-on: `%APPDATA%\Blender Foundation\Blender\5.3\extensions\lab_blender_org\mcp`, v1.0.3, "Blender Lab", min Blender 5.1. It is the Blender-side socket bridge, `DEFAULT_PORT = 9876`, needs *Online access*, auto-starts ~1 s after registration when enabled in its preferences. It runs pasted Python in a weak sandbox (blocks only `sys.exit` and 4 `wm.*` operators); file reads/writes are allowed.
- GPU: NVIDIA GeForce RTX 3080, driver 621.47.
- Known sizes for checks: EG base `650 × 708.8`, enclosure `1080 × 950 × 820`, bench `1220 × 1220` (`docs/tasks/README.md` state lines).
- `cad/v6/jlc-step/` and `cad/vendor/` hold single parts only, not the machine.
