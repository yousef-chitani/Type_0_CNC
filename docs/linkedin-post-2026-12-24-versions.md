# LinkedIn post: every version (clip final, 24 Dec 2026)

For the owner to edit and post, after `docs/linkedin-post-2026-12-24-moves.md` and before the redo of the earlier post. Video: `docs/img/linkedin/2026-12-24-versions/versions.mp4` (silent). Post the version with music, local only: `cad/v6/render/versions/versions-music.mp4` in the worktree `angry-haslett-b685e7`. The track is commercial, so it stays out of this public repo.

## Post

Every version of my CNC mill so far.

v1 was a big epoxy granite casting on a steel stand, and far too heavy to ever move. By v4 I had too many parts that someone else would have to make for me. I moved on from v5 before finishing it, so it's not in the clip.

v6.1 is the one I'm planning to build.

#CNC #MechanicalEngineering #PrintNC #Fusion360

## Alt text

CAD animation of six versions of a CNC mill. The camera swings from side to side while the spindle keeps moving, and the machine changes around it. Labels point out what changed. v1: huge cast base, moving table. v2: smaller castings, tool wheel. v3: 12-tool wheel, one cast tub. v4: back to a moving table, aluminium base. v6: moving gantry, full enclosure, built-in monitor. v6.1: smaller enclosure, monitor on an arm, electronics under the bench. It then loops back to v1.

## Sources

| Version | Model | Notes |
|---|---|---|
| v1 | `cad/out/type0.step` (5 Nov 2026) | The file has no colours: plain greys added |
| v2 | `cad/v2/out/assembly/type0_assembly.step` on the bench from `cad/v2/out/type0_v2_on_bench.step` | Put together at the position of the simpler machine in the bench file. MDF enclosure and the boxes standing for equipment left out |
| v3 | Fusion `Type_0_v3`, version 42 | No bench in the model. Tub came out black: grey added. The body "Joint screws added (D-262)" is left out: its screws belong to several axes, so it cannot move |
| v4 | Fusion `Type_0_v4`, version 6 | No bench in the model |
| v5 | Fusion `Type_0_v5`, version 8 | Left out (owner): never finished, no Z axis or spindle fitted |
| v6 | `cad-old.blend`, the wide layout before v6.1 | From the 23 Dec clip |
| v6.1 | `cad-v6.1.blend`, from Fusion `Type_0_v6.1` | From the 24 Dec clip. Its machine is one body, split by axis with v6's part names; unmoved, it renders the same as the original scene |

Facts in the post: v1's base casting is 265 kg (`cad/out/dimensions.md`) and v2 was made smaller so it could be moved (D-71); too many commissioned parts in v4 (D-338).

Labels: v2 smaller castings D-71, tool wheel D-73; v3 one cast tub D-137, 12-tool wheel from the model (12 holders); v4 moving table D-305, aluminium extrusion base with epoxy granite fill D-306; v6 moving gantry (kept from v5, D-341), enclosure D-404, monitor in the front D-406; v6.1 smaller enclosure, monitor on an arm and electronics under the bench D-476 to D-484.

## How it was made

`tools/blender/cad_versions_clip.py` (frames, then the cut) and `tools/blender/add_music.py`; the exact commands are at the top of the first. The camera and the spindle nose follow one path through all the cuts. The spindle's path is made up for the clip, not a real program; it stays inside each machine's rails. The side bellows of v6 and v6.1 squeeze and stretch with the gantry; in the CAD they are drawn for one position only. v3 and v4 were exported from Fusion read-only on 24 Dec; all documents were unmodified before and after. Music: Erothyme, "Even Iff" (album Piecewise), 85 beats a minute, 8 bars from 28.235 s: v1 to v4 have four beats each, v6 six and v6.1 ten, so picture and music loop together.
