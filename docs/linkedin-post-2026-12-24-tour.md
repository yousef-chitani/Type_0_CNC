# LinkedIn post: a tour of the machine (24 Dec 2026)

For the owner to edit and post. The 12 Dec renders post (`docs/linkedin-post-2026-12-12-renders.md`) again, as a short clip in the style of `docs/linkedin-post-2026-12-24-moves.md`. Video: `docs/img/linkedin/2026-12-24-tour/tour.mp4` (the owner's own voice, subtitles burnt in).

Model: `Type_0_v6.1`, exported 24 Dec. Facts: frame and gantry from steel hollow section (120 x 80 x 6 and 120 x 120 x 8, BOM G16), steel gantry on a cast epoxy granite base (D-383), small parts, first order 15 Jan 2027 (D-465), shed (D-90). Only a front-row tool change is shown, and the curtain in front of the rack is hidden for it. The holders carry no cutters. The monitor stays swung out, because in front it would stop the right door; it shows the LinuxCNC simulator with this machine's config, sped up 8 times. The change and the run over the plate were checked for clashes (nearest points of the moving parts); screws and couplings do not turn in the clip.

The voice is take 11 of 24 Dec, one recording (the last try of each line). **Final (owner, 24 Dec), 30 s:** `tour-final.mp4` is this clip and `tour-final-music.mp4` the same with music; both are also in `cad/v6/render/linkedin-2026-12-24-tour/` in the main checkout (local only), with the takes and the earlier versions beside them. The music is commercial, so it stays out of this public repo.

Made with, in order: `tools/blender/split_machine.py`, `cad_tour_scene.py`, `cad_tour_clip.py` (motion in `cad_tour_moves.py`), `voice_join.py`, `voice_recorder.py --clean`, `add_music.py` (repeat 2.58, level -27, start 13.845). Run Blender through `tools/blender/one_blender.py`.

## Post

This is the CNC mill I'm going to build in my shed.

It has a steel gantry on a cast epoxy granite base, and it's designed for small parts in aluminium, brass and steel.

I start ordering parts in January. I can't wait to see the real one next to this.

#CNC #MechanicalEngineering #PrintNC #Fusion360

## Alt text

CAD animation of a CNC mill on a timber bench. The enclosure doors open and a line wipes the enclosure away. The steel frame and gantry light up, then the cast base. The spindle runs over the fixture plate, puts a tool back in the rack behind it and picks up another. The line wipes the enclosure back on and the clip ends on its first frame, so it loops.

## Voiceover, as spoken

This is the CNC mill I'm going to build in my shed. The frame and gantry are assembled from steel hollow section, while the base is cast from epoxy granite. It's designed to make small parts in aluminium, brass and steel, and it can change tools automatically. I'll start ordering parts in January, and, if it all goes to plan...
