# Next session

## Context (≤5 lines)
**76th session (10 Dec 2026)** started task 35, the V6 Mod X-Roller: a 5-plate 6061 box replacing PrintNC's `XRollers` RHS top tube, shim and nut/fill plates (owner: X roller before P3; keep the bent 304SS bottom and the Z plate). Unsaved Fusion design `Type_0_v6_Mod_X_Roller` holds the real geometry (`tools/fusion/v6_mod_x_roller_import.py`). Design doc written and builder-checked, **not yet approved**. P3/P4 (Wave 1 orders, print packs) wait after this.

## Do this bundle: task 35 (Mod X-Roller)
- [ ] **1. Get the owner's answer and approval.** Ask: the box is open at the top (Z 540), less stiff in torsion than the closed 120×80×3 RHS. Match the RHS? If short, may a 6th top plate at Z 540 be added? Put the answer in the doc, get the doc approved, record D-429 in `docs/decisions.md` (+ tasks README rule line).
- [ ] **2. Plan:** invoke `superpowers:writing-plans` on the approved doc.
- [ ] **3. Build** in `Type_0_v6_Mod_X_Roller` (component `V6 Mod X-Roller (6061-T6)` + `Mod X-Roller Fasteners`): plates, holes, fasteners; DFM, DFA, clash check over full X travel; script it in `tools/fusion/`.

## Files to load
- `.claude/CODEMAP.md`
- `docs/superpowers/specs/2026-12-10-mod-x-roller-design.md` (whole; it has every measured interface)
- `docs/HANDOVER.md` 76th entry (top)
- `docs/decisions.md` D-425 row only (the Y roller it copies)

## Already known (don't re-investigate)
- If `Type_0_v6_Mod_X_Roller` is not open (Fusion restarted, not saved), rebuild it: run `tools/fusion/v6_mod_x_roller_import.py` through `fusion_mcp_execute` with `Type_0_v6` active (exec the file, call `run`). It gates on centre of mass + volume (bboxes are loose on rotated bodies).
- The DFU1605 flange sits OUTSIDE the box (X −152.5..−142.5); inside only the Ø28 body (Z 471) needs clearing.
- Fusion: never save documents; never touch `Type_0_v6_Mod_Y_Roller`. `git commit` needs `-c user.name=Claude -c user.email=noreply@anthropic.com`. Never commit the 2 untracked owner `*.step` files. `tools/codemap.py` reads `git ls-files`: `git add` new files first.
- P3/P4 bundle text is in git history of this file (commit c744b1e).

## Done when
- Plates and fasteners modelled and checked in `Type_0_v6_Mod_X_Roller`, D-429 recorded, `python tools/codemap.py --check` passes.

## Then
Hand over (`CLAUDE.md`), commit and push, and write the next `.claude/NEXT_PROMPT.md` (STEP exports, BOM `M12`/new line/`X21`, edge jigs, port into `Type_0_v6`; then P3).
