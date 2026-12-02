# LinkedIn update post (draft, 2 Dec 2026)

Draft for the owner to edit and post. Facts are from D-413 in `docs/decisions.md` and the live
`Type_0_v6` model. Follows the 30 Nov introduction post (`docs/linkedin-post.md`).
Nothing is built yet.

## Post

Type 0 update: I've sealed the electronics off from the machine.

After my last post, people on the PrintNC forum pointed out an oversight. With flood coolant, mist and hot chips don't stay in the work area. They get past the right-hand bellows, and on my design that led straight to the stepper drivers, PSUs and VFD.

So the right-hand bay is now two compartments:

- Upper: stepper drivers, power supplies, VFD and the PC, above a sealed floor panel.
- Lower: the X motor and the air panel.

Every cable that crosses the floor goes through a sealed connector: Deutsch DT for motors, encoders and sensors, Neutrik PowerCON for mains in and coolant pump out, and an EMC gland for the spindle cable.

Decision 413 in the log. Thanks to everyone who took the time to pick holes in it.

#CNC #MechanicalEngineering #PrintNC #LinuxCNC #Fusion360 #DesignForManufacture

## First comment

Design log (D-413 for this change), BOM and CAD notes: https://github.com/yousef-chitani/Type_0_CNC

## Images, in order (`docs/img/linkedin/2026-12-02/`)

| File | Alt text |
|---|---|
| `1-sealed-electronics-bay.png` (lead) | CAD model of the CNC mill on its bench, with the upper right-hand door open on the electronics bay and the lower door closed |
| `3-two-bays-one-floor.png` | Both right-hand doors open: electronics above a sealed floor, motors and the pneumatic panel below, with connectors passing through the floor |
| `2-inside-the-upper-bay.png` | Inside the upper bay: stepper drivers, breakers, power supplies, VFD and exhaust fan on a steel backplate, above the connector floor |
| `4-bulkhead-connector-plate.png` | The removable connector plate on its own: rows of Deutsch DT connectors, two PowerCON sockets and an EMC cable gland |
| `5-rear-exhaust-louvre.png` | Rear of the enclosure with the 3D-printed exhaust louvre over the 120 mm fan |

## Notes for the owner
- Post text is the owner's edit (2 Dec 2026), lightly polished.
- The images were taken from the unsaved live `Type_0_v6` (D-413 state). If you change the model before saving, retake them.
- Optional: drop image 5 if you want four images; the first three tell the story.
