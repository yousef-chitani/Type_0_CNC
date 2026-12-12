# LinkedIn post: renders and film (draft, 12 Dec 2026)

Draft for the owner to edit and post. Facts from `docs/tasks/36-blender-renders.md` (tool change
study and "Seat height corrected"). Nothing is built yet, and the fix is not decided.

## Post

Type 0 update: the renders found a problem the CAD didn't show me.

I wanted a short film of the mill: doors open, a tool change, doors close. To animate the tool change, every move had to be worked out from the real travels in the model.

The front 7 tools work. The rear 7 don't:

- A tool has to slide 14.5 mm to clear its fork. At the rear row, the gantry has 13.8 mm of travel left.
- The coolant ring under the spindle also hits the tool changer's top cover.

You can't see either one in a parked model. They only show up when the machine moves.

So the film only shows the front row, and the rear row still needs a fix. Better to find it now than after the parts are printed and cut.

Modelled in Fusion 360, rendered in Blender. Nothing is built yet: parts get ordered in January.

#CNC #MechanicalEngineering #PrintNC #Fusion360 #Blender #DesignForManufacture

## First comment

Design log, BOM and LinuxCNC config: https://github.com/yousef-chitani/Type_0_CNC

## Media: film (recommended)

`docs/img/renders/v6_film.mp4` (30 s, 1920 x 1080, 18 MB). Upload it to LinkedIn directly.
Thumbnail: `docs/img/renders/v6_front_open.png`.

Alt text: Rendered film of a CNC mill on a plywood bench. The enclosure doors open, the spindle
puts one tool back in the rack and picks up another, then the doors close.

## Media: stills (instead of the film, or for a later post)

In this order, all in `docs/img/renders/`. If you use these, change "So the film only shows the
front row, and the rear row" to "The rear row", and "I wanted" to "I've been making".

| File | Alt text |
|---|---|
| `v6_hero_low.png` (lead) | The CNC mill on its plywood bench with black drawers, enclosure doors open |
| `v6_machine.png` | The mill without its enclosure: steel moving gantry, spindle and drilled fixture plate |
| `v6_atc_rack.png` | Two rows of seven ISO20 tool holders behind the fixture plate |
| `v6_spindle.png` | Close-up of the spindle and blue coolant ring above the fixture plate |
| `v6_gantry_rear.png` | The gantry from the rear, with red printed covers and cable brackets |

## Notes for the owner
- The film hides the tool changer's front curtain and has no cutters in the holders.
