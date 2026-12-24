# LinkedIn post: every version (draft, 24 Dec 2026)

For the owner to edit and post, after `docs/linkedin-post-2026-12-24-moves.md` and before the redo of the earlier post. Video: `docs/img/linkedin/2026-12-24-versions/versions.mp4` (silent). Post the version with music, local only: `cad/v6/render/versions/versions-music.mp4` in the worktree `angry-haslett-b685e7`. The track is commercial, so it stays out of this public repo.

## Post

Every version of my CNC mill so far, all at the same scale.

v1 was a big epoxy granite casting on a steel stand, and far too heavy to ever move. By v4 I had too many parts that someone else would have to make for me. I moved on from v5 before finishing it, so it's not in the clip.

v6.1 is the one I'm planning to build.

#CNC #MechanicalEngineering #PrintNC #Fusion360

## Alt text

CAD models of six versions of a CNC mill, shown one after another from the same angle and at the same scale. v1 is a plain cast block and gantry on a steel stand. v2 is smaller and sits on a timber bench. v3 is wider, with a moving gantry over a cast tub and a tool wheel at the front. v4 has a fixed gantry, a moving table and the tool wheel at the side. v6 is fully enclosed on a bench with drawers and a built-in monitor. v6.1 is narrower, with the monitor and a keyboard on an arm. It then loops back to v1.

## Sources

| Version | Model | Notes |
|---|---|---|
| v1 | `cad/out/type0.step` (5 Nov 2026) | The file has no colours: plain greys added |
| v2 | `cad/v2/out/assembly/type0_assembly.step` on the bench from `cad/v2/out/type0_v2_on_bench.step` | Put together at the position of the simpler machine in the bench file. MDF enclosure and the boxes standing for equipment left out |
| v3 | Fusion `Type_0_v3`, version 42 | No bench in the model. Tub came out black: grey added |
| v4 | Fusion `Type_0_v4`, version 6 | No bench in the model |
| v5 | Fusion `Type_0_v5`, version 8 | Left out (owner): never finished, no Z axis or spindle fitted |
| v6 | `cad-old.blend`, the wide layout before v6.1 | From the 23 Dec clip |
| v6.1 | `cad-v6.1.blend`, from Fusion `Type_0_v6.1` | From the 24 Dec clip |

Facts in the post: v1's base casting is 265 kg (`cad/out/dimensions.md`) and v2 was made smaller so it could be moved (D-71); too many commissioned parts in v4 (D-338).

## How it was made

`tools/blender/cad_versions_clip.py` (stills, then the cut) and `tools/blender/add_music.py`; the exact commands are at the top of the first. v3 to v5 were exported from Fusion read-only on 24 Dec; all documents were unmodified before and after. Music: Erothyme, "Even Iff" (album Piecewise), 85 beats a minute, 4 bars from 28.235 s: v1 to v6 have two beats each and v6.1 has six, so picture and music loop together.
