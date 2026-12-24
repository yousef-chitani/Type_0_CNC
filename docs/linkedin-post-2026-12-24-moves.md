# LinkedIn post: a smaller footprint (clip final, 24 Dec 2026)

For the owner to edit and post. The second take on `docs/linkedin-post-2026-12-23-smaller.md`: post one or the other. Video: `docs/img/linkedin/2026-12-24-moves/moves.mp4` (the owner's own voice, subtitles burnt in). The monitor shows real footage of the LinuxCNC simulator with this machine's config, sped up 8 times.
The new layout is `Type_0_v6.1` (v7, exported 24 Dec); the large one is the layout before it.
Facts: D-476 to D-484 (smaller layout, monitor on an arm, keyboard); 489 decisions in the log on 24 Dec; parts shown: D-39, D-383, D-385, D-479, D-484. The scrolling log leaves out rows with prices, shops, people and dates (`tools/blender/decision_log.py`). Made with `tools/blender/cad_moves_clip.py`; the voice is takes 20 and 23, joined with `tools/blender/voice_join.py` (pieces in `cad/v6/render/voice/read-2.txt`, local) and cleaned with `tools/blender/voice_recorder.py`. A version with music is local only, `cad/v6/render/linkedin-2026-12-24/moves-music.mp4` in the main checkout, with the voice takes beside it (made with `tools/blender/add_music.py`, repeat 2.58, level -27, start 13.845; the edits are timed to its beat): the track is commercial, so it stays out of this public repo.

## Post

I've been working on the design of my CNC mill, and this week was about making its footprint smaller.

The electronics have moved from the side to the front, and the pneumatic panel has gone to the rear, both under the bench. The monitor is on an arm now with the HMI under it, so I can move it to wherever I'm working.

These are just some of the recent changes. I keep a log of every decision I make on this machine and it's past 400 now, which I think will help a lot when I start putting it together.

#CNC #MechanicalEngineering #PrintNC #Fusion360

## Alt text

CAD animation of a CNC mill on a timber bench. The electronics panel slides out of the side and round to the front while a line wipes across to a smaller version of the machine. The line wipes back, and the pneumatic panel does the same towards the rear. Both versions are shown side by side from above, the new one narrower. Then the monitor swings out on its arm to show LinuxCNC running above a keyboard, swings back in, and moves forward and back. A log of design decisions scrolls past until it blurs, then five parts light up in turn with their number in the log: the spindle, the cast base, the fixture plate, the keyboard and the tool locker. It ends on the first frame, so it loops.

## Voiceover, as spoken

I've been working on the design of my CNC mill. This week I've made the footprint smaller by moving the electronics panel from the side to the front, and the pneumatic panel from the side to the rear. I've also mounted the monitor on an arm and put the HMI under it, giving me the freedom to move it around. These are just some of the refinements I've made recently. I have a log of over 400 decisions I've made. I want to get it right before I actually build the machine, and that's why...
