# Fastener register and reach check (draft, 25 Dec 2026)

**Status: proposed, waiting for the owner's yes.** Part 2 (assembly) of the digital twin, D-511 to D-513. Nothing is built.

**Why.** The owner wants proof that every screw fits its hole and that a tool and a hand can really get there. The December test run could not show either.

## What the model has today
From `cad/v6/v61_boxes_2026-12-25.json` (`Type_0_v6.1`, 1,540 bodies, sizes and names only):
- 872 bodies are just called "Body 1", "Body 2" and so on.
- 82 bodies have a name that says screw, washer, nut or stud. A rough search by head size finds about 176 screw-shaped bodies; it can miss low-head and countersunk ones.
- Three parts-list lines alone (`X18`, `X20`, `X21`) come to about 300 screws.

So names cannot be trusted. Fasteners and holes must be found from their shape, then numbered.

## 1. Numbering
One group per joint, meaning the parts held by one set of screws. The screw and its holes share a number, so what belongs together is plain to read:

| Item | Number | Example |
|---|---|---|
| Fastener | `F07-03` | group 7, screw 3 |
| Its holes, from the head down | `H07-03a`, `H07-03b` | a = clearance hole in the first part, b = thread in the second |
| Nut, washer | `N07-03`, `W07-03` | |
| Hole with no fastener | `P12-01` | with its purpose: dowel, cable, drain, adjustment |

- The register is `docs/fasteners.csv`: number, step, size, length, head, both parts, hole size and depth, thread length, tool, who makes the hole, parts-list line, results.
- In Fusion the number is stored as an attribute on the body or hole face. Bodies keep their names, because the scripts in `tools/fusion/` find them by name.
- The same group number goes on the drill drawings, the screw bags and the assembly steps.

## 2. Checks on the register
1. Every fastener has all its holes. Every hole has a fastener or a stated purpose.
2. The holes of one screw line up, within the play of the clearance hole.
3. Sizes agree: thread, clearance, counterbore, washer.
4. The screw is long enough to hold and does not hit the bottom. Minimum thread length: 1 x the screw size in steel, 1.5 x in aluminium (rule of thumb, owner to agree). Thin tube walls are listed separately.
5. The screw has a straight way in at its own step.
6. Counts per size and length match `docs/bom.csv`.

## 3. Can a tool and a hand reach it?
Tested at the step where the screw is tightened, with only the parts fitted so far.

1. **Access width.** For each screw: the largest ball that can travel from open air to its head. One number in mm, from one map of free space per step. Wide ones pass at once, and only the narrow ones need steps 2 and 3.
2. **Tool.** The owner's real tools are placed in the screw: short and long hex key, ball end, bit with extension, ratchet, spanner. Each is tried all the way round. It must go in, turn far enough to take the next bite (60 degrees for a hex key, one click for a ratchet) and come out. The simplest tool that works is written in the register.
3. **Hand.** Where the tool's handle ends, a hand must fit and have a way out to open air, with the forearm behind it. Three shapes: fist on a handle, flat hand, two fingers. Sizes are the owner's own. A loose nut needs a second hand or spanner at the same time.
4. **Sight.** Screws that cannot be seen are marked "blind". That is a warning, not a failure.

**Result:** green, amber or red on the 3D model, with the reason and a fix to try in this order: tighten it at an earlier step, use another tool, use another screw, change the part.

**Servicing:** the same check on the finished machine for what must come off again: spindle, ballscrews, Y belts, tool rack, electronics plate.

## 4. Proving the checker
- Plant faults: a hole moved 1 mm, a missing hole, a screw 5 mm too long, a wall 15 mm in front of a head. All must be found.
- It must find the tight places Gemini measured on 18 Dec, such as the two centre screws of the front Y risers, with 20.2 mm above the head.
- Try three to five amber places by hand on real parts once the bench and cabinet exist, and correct the hand sizes if the result is wrong.

## 5. Limits
- Hands are soft and the model hand is not: amber means "try it", for example with a printed or cardboard copy.
- It does not say whether a screw is strong enough, only that it can be fitted.
- The bench, enclosure and console have no screws in the model yet. They must be drawn, or listed as not checked.

## Needed from the owner
- Hand sizes in mm: width of the fist, width and thickness of the flat hand, thickness of the forearm, elbow to fingertip.
- Which hex keys, ratchet, extensions and spanners you have.

## Approaches considered
| | For | Against |
|---|---|---|
| **Numbers found from shape, access width first, exact tool and hand test on the narrow ones (chosen)** | Finds screws whatever they are called; fast; one number to read per screw | The free-space map must be written |
| Number and check by hand in Fusion | No code | Hundreds of screws, and again after every change |
| Full human model (ergonomics software) | Realistic posture | Another program to learn and feed; more than one screw needs |
