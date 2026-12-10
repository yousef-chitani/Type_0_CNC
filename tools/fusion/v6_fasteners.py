"""Model all missing Type_0_v6 machine fasteners into a dedicated component
'V6 Fasteners (Modeled)' with accurate ISO 4762 SHCS, ISO 10642 CSK, DIN 125
washers, and DIN 985 hex/nyloc nuts.

Re-runnable: replaces any existing 'V6 Fasteners (Modeled)' occurrence.
Never saves the Fusion document (owner saves).
"""
import math
import adsk.core
import adsk.fusion

ROOT_NAME = "V6 Fasteners (Modeled)"

# ISO 4762 SHCS dimensions (mm): size -> (d, dk, k)
SHCS = {
    "M3": (3.0, 5.5, 3.0),
    "M4": (4.0, 7.0, 4.0),
    "M5": (5.0, 8.5, 5.0),
    "M6": (6.0, 10.0, 6.0),
    "M8": (8.0, 13.0, 8.0),
}

# ISO 10642 CSK dimensions (mm): size -> (d, dk, k)
CSK = {
    "M3": (3.0, 6.0, 1.7),
}

# DIN 125 Flat Washer (mm): size -> (d_in, d_out, thick)
WASHER = {
    "M4": (4.3, 9.0, 0.8),
    "M5": (5.3, 10.0, 1.0),
    "M6": (6.4, 12.0, 1.6),
    "M8": (8.4, 16.0, 1.6),
}

# DIN 985 Nyloc / Hex Nut (mm): size -> (across_flats, height)
NUT = {
    "M4": (7.0, 5.0),
    "M5": (8.0, 5.0),
    "M6": (10.0, 6.0),
}


# DIN 7984 Low-Head SHCS dimensions (mm): size -> (d, dk, k)
LOW_SHCS = {
    "M6": (6.0, 10.0, 4.0),
}


def make_low_shcs(tb, origin_mm, dir_vec, size, length_mm):
    """DIN 7984 low-head SHCS (k=4.0 for M6) for tight clearances (e.g. behind timing belt)."""
    d, dk, k = LOW_SHCS[size]
    ox, oy, oz = origin_mm
    dx, dy, dz = dir_vec
    p_head_top = pt(ox - dx * k, oy - dy * k, oz - dz * k)
    p_bear = pt(ox, oy, oz)
    p_tip = pt(ox + dx * length_mm, oy + dy * length_mm, oz + dz * length_mm)
    head = cyl(tb, p_head_top, p_bear, dk / 2.0)
    shank = cyl(tb, p_bear, p_tip, d / 2.0)
    tb.booleanOperation(head, shank, adsk.fusion.BooleanTypes.UnionBooleanType)
    return head


def pt(x, y, z):
    return adsk.core.Point3D.create(x / 10.0, y / 10.0, z / 10.0)


def cyl(tb, p1, p2, r_mm):
    return tb.createCylinderOrCone(p1, r_mm / 10.0, p2, r_mm / 10.0)


def cone(tb, p1, r1_mm, p2, r2_mm):
    return tb.createCylinderOrCone(p1, r1_mm / 10.0, p2, r2_mm / 10.0)


def make_shcs(tb, origin_mm, dir_vec, size, length_mm):
    """origin_mm = head bearing face (underside of head); dir_vec = unit vector along shank."""
    d, dk, k = SHCS[size]
    ox, oy, oz = origin_mm
    dx, dy, dz = dir_vec
    p_head_top = pt(ox - dx * k, oy - dy * k, oz - dz * k)
    p_bear = pt(ox, oy, oz)
    p_tip = pt(ox + dx * length_mm, oy + dy * length_mm, oz + dz * length_mm)
    head = cyl(tb, p_head_top, p_bear, dk / 2.0)
    shank = cyl(tb, p_bear, p_tip, d / 2.0)
    tb.booleanOperation(head, shank, adsk.fusion.BooleanTypes.UnionBooleanType)
    return head


def make_csk(tb, origin_mm, dir_vec, size, length_mm):
    """origin_mm = flush top face of countersunk head; dir_vec = unit vector along shank."""
    d, dk, k = CSK[size]
    ox, oy, oz = origin_mm
    dx, dy, dz = dir_vec
    p_top = pt(ox, oy, oz)
    p_neck = pt(ox + dx * k, oy + dy * k, oz + dz * k)
    p_tip = pt(ox + dx * length_mm, oy + dy * length_mm, oz + dz * length_mm)
    head = cone(tb, p_top, dk / 2.0, p_neck, d / 2.0)
    shank = cyl(tb, p_neck, p_tip, d / 2.0)
    tb.booleanOperation(head, shank, adsk.fusion.BooleanTypes.UnionBooleanType)
    return head


def make_washer(tb, origin_mm, dir_vec, size):
    """origin_mm = face toward bolt head; extrudes along dir_vec by thickness."""
    din, dout, t = WASHER[size]
    ox, oy, oz = origin_mm
    dx, dy, dz = dir_vec
    p1 = pt(ox, oy, oz)
    p2 = pt(ox + dx * t, oy + dy * t, oz + dz * t)
    outer = cyl(tb, p1, p2, dout / 2.0)
    inner = cyl(tb, p1, p2, din / 2.0)
    tb.booleanOperation(outer, inner, adsk.fusion.BooleanTypes.DifferenceBooleanType)
    return outer


def make_nut(tb, origin_mm, dir_vec, size):
    """Simplified cylinder-with-bore DIN 985 nut envelope (across-corners diameter)."""
    af, h = NUT[size]
    d_outer = af / math.cos(math.radians(30.0))  # across corners
    d_inner = float(size[1:])
    ox, oy, oz = origin_mm
    dx, dy, dz = dir_vec
    p1 = pt(ox, oy, oz)
    p2 = pt(ox + dx * h, oy + dy * h, oz + dz * h)
    outer = cyl(tb, p1, p2, d_outer / 2.0)
    inner = cyl(tb, p1, p2, d_inner / 2.0)
    tb.booleanOperation(outer, inner, adsk.fusion.BooleanTypes.DifferenceBooleanType)
    return outer


def add_group(parent_comp, tb, name, bodies_with_names):
    occ = parent_comp.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp = occ.component
    comp.name = name
    bf = comp.features.baseFeatures.add()
    bf.startEdit()
    for bname, body in bodies_with_names:
        rb = comp.bRepBodies.add(body, bf)
        rb.name = bname
    bf.finishEdit()
    return occ


def run(_context: str):
    app = adsk.core.Application.get()
    assert app.activeDocument.name == "Type_0_v6", f"Wrong doc: {app.activeDocument.name}"
    design = adsk.fusion.Design.cast(app.activeProduct)
    root = design.rootComponent
    tb = adsk.fusion.TemporaryBRepManager.get()

    # Remove previous run if present
    for occ in list(root.occurrences):
        if occ.component.name == ROOT_NAME:
            occ.deleteMe()

    top_occ = root.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    top = top_occ.component
    top.name = ROOT_NAME

    counts = {}

    def record(key, n):
        counts[key] = counts.get(key, 0) + n

    # 1. Fixture Plate Hold-Downs: 8x M8x45 SHCS (12.9)
    items = []
    for i, (x, y) in enumerate(
        [(x, y) for x in (-175.0, -75.0, 75.0, 175.0) for y in (85.0, 285.0)], 1
    ):
        items.append((f"M8x45_{i}", make_shcs(tb, (x, y, 156.0), (0, 0, -1), "M8", 45.0)))
    add_group(top, tb, "Fixture Plate Hold-Downs (8x M8x45 SHCS)", items)
    record("M8x45 SHCS (12.9)", 8)

    # 2. Y Splash Shields to YFrame: 8x M6x20 SHCS + M6 Washers (A2)
    items = []
    idx = 0
    for sx in (-1, 1):
        for y in (160.0, 330.0, 500.0, 670.0):
            idx += 1
            # Inboard PC face is X = sx * 319.0; washer sits on inboard face, screw points outboard (sx, 0, 0)
            w_orig = (sx * (319.0 - 1.6), y, 160.0)
            items.append((f"M6_Washer_{idx}", make_washer(tb, w_orig, (sx, 0, 0), "M6")))
            items.append((f"M6x20_{idx}", make_shcs(tb, w_orig, (sx, 0, 0), "M6", 20.0)))
    add_group(top, tb, "Y Splash Shields (8x M6x20 SHCS + Washers)", items)
    record("M6x20 SHCS (A2)", 8)
    record("M6 Washer (A2)", 8)

    # 3. Y1/Y2 Drive-Side BK12 Risers to YFrame: 4x M6x20 + 2x M6x30 SHCS (12.9)
    items = []
    idx20, idx30 = 0, 0
    for sx in (-1, 1):
        for rx in (350.0, 380.0):
            idx20 += 1
            items.append((f"M6x20_{idx20}", make_shcs(tb, (sx * rx, 35.0, 211.5), (0, 0, -1), "M6", 20.0)))
        idx30 += 1
        items.append((f"M6x30_{idx30}", make_shcs(tb, (sx * 365.0, 15.6, 223.5), (0, 0, -1), "M6", 30.0)))
    add_group(top, tb, "Y BK12 Risers to YFrame (4x M6x20 + 2x M6x30 SHCS)", items)
    record("M6x20 SHCS (12.9)", 4)
    record("M6x30 SHCS (12.9)", 2)

    # 4. Y Front BK12 Blocks to Risers: 8x M6x35 SHCS (12.9)
    items = []
    idx = 0
    for sx in (-1, 1):
        for rx in (342.0, 388.0):
            for ry in (9.1, 22.1):
                idx += 1
                items.append((f"M6x35_{idx}", make_shcs(tb, (sx * rx, ry, 256.0), (0, 0, -1), "M6", 35.0)))
    add_group(top, tb, "Y Front BK12 to Risers (8x M6x35 SHCS)", items)
    record("M6x35 SHCS (12.9)", 8)

    # 5. Y Motor Belt Plates to Risers: 4x M6x20 DIN 7984 Low-Head SHCS + M6 Washers (12.9/8.8)
    # Standard M6 SHCS (k=6mm) + 1.6mm washer = 7.6mm clashes with HTD 5M-300 belt (Y=-12.6, 6.6mm gap).
    # DIN 7984 Low-Head (k=4.0mm) + 1.6mm washer = 5.6mm -> 1.0mm clear of belt!
    items = []
    idx = 0
    for sx in (-1, 1):
        for rx in (345.0, 385.0):
            idx += 1
            w_orig = (sx * rx, -7.6, 215.0)
            items.append((f"M6_Washer_{idx}", make_washer(tb, w_orig, (0, 1, 0), "M6")))
            items.append((f"M6x20_LowHead_{idx}", make_low_shcs(tb, w_orig, (0, 1, 0), "M6", 20.0)))
    add_group(top, tb, "Y Motor Belt Plates to Risers (4x M6x20 Low-Head + Washers)", items)
    record("M6x20 Low-Head SHCS (DIN 7984)", 4)
    record("M6 Washer (12.9/BZP)", 4)

    # 6. Y1/Y2 24HS40 Motors to Belt Plates: 8x M5x16 SHCS + M5 Washers (12.9)
    items = []
    idx = 0
    for sx in (-1, 1):
        for rx in (340.0, 390.0):
            for rz in (130.0, 180.0):
                idx += 1
                w_orig = (sx * rx, -7.0, rz)
                items.append((f"M5_Washer_{idx}", make_washer(tb, w_orig, (0, 1, 0), "M5")))
                items.append((f"M5x16_{idx}", make_shcs(tb, w_orig, (0, 1, 0), "M5", 16.0)))
    add_group(top, tb, "Y1-Y2 Motors to Belt Plates (8x M5x16 SHCS + Washers)", items)
    record("M5x16 SHCS (12.9)", 8)
    record("M5 Washer (12.9/BZP)", 8)

    # 7. Y PETG Belt Covers (2x) to YFrame: 4x M6x20 SHCS + M6 Washers (A2)
    # Note: flange is Y=-12..-6; 6mm spacer needed to YFrame Y=0 (flagged in audit!)
    items = []
    idx = 0
    for sx in (-1, 1):
        for rx in (333.0, 397.0):
            idx += 1
            w_orig = (sx * rx, -13.6, 95.0)
            items.append((f"M6_Washer_{idx}", make_washer(tb, w_orig, (0, 1, 0), "M6")))
            items.append((f"M6x20_{idx}", make_shcs(tb, w_orig, (0, 1, 0), "M6", 20.0)))
    add_group(top, tb, "Y Belt Covers (4x M6x20 SHCS + Washers)", items)
    record("M6x20 SHCS (A2)", 4)
    record("M6 Washer (A2)", 4)

    # 8. X HM12-60 Riser to XGantry: 4x M6x25 SHCS (12.9)
    items = []
    idx = 0
    for rx in (313.5, 376.0):
        for ry in (600.2, 630.2):
            idx += 1
            items.append((f"M6x25_{idx}", make_shcs(tb, (rx, ry, 448.0), (0, 0, -1), "M6", 25.0)))
    add_group(top, tb, "X HM12-60 Riser to XGantry (4x M6x25 SHCS)", items)
    record("M6x25 SHCS (12.9)", 4)

    # 9. X HM12-60 to Riser: 4x M6x45 + 2x M6x35 SHCS (12.9)
    items = []
    idx45, idx35 = 0, 0
    for rx in (348.2, 361.2):
        for ry in (592.2, 638.2):
            idx45 += 1
            items.append((f"M6x45_{idx45}", make_shcs(tb, (rx, ry, 495.0), (0, 0, -1), "M6", 45.0)))
    for ry in (592.2, 638.2):
        idx35 += 1
        items.append((f"M6x35_{idx35}", make_shcs(tb, (391.2, ry, 484.0), (0, 0, -1), "M6", 35.0)))
    add_group(top, tb, "X HM12-60 to Riser (4x M6x45 + 2x M6x35 SHCS)", items)
    record("M6x45 SHCS (12.9)", 4)
    record("M6x35 SHCS (12.9)", 2)

    # 10. X 24HS40 Motor to HM12-60: 4x M5x20 SHCS (12.9)
    items = []
    idx = 0
    for ry in (590.5, 640.0):
        for rz in (460.3, 509.7):
            idx += 1
            items.append((f"M5x20_{idx}", make_shcs(tb, (439.2, ry, rz), (-1, 0, 0), "M5", 20.0)))
    add_group(top, tb, "X Motor to HM12-60 (4x M5x20 SHCS)", items)
    record("M5x20 SHCS (12.9)", 4)

    # 11. V6 KSS 80mm Coolant Ring Split Clamp: 1x M5x25 SHCS + M5 Nut (A2)
    items = [
        ("M5x25_1", make_shcs(tb, (-242.5, 380.3, 480.3), (1, 0, 0), "M5", 25.0)),
        ("M5_Nut_1", make_nut(tb, (-227.5, 380.3, 480.3), (1, 0, 0), "M5")),
    ]
    add_group(top, tb, "KSS Coolant Ring Clamp (1x M5x25 SHCS + Nut)", items)
    record("M5x25 SHCS (A2)", 1)
    record("M5 Nyloc Nut (A2)", 1)

    # 12. ATC HGR15 Rails (2x 350mm) to EG Base: 10x M4x20 SHCS (A2)
    items = []
    idx = 0
    for sx in (-1, 1):
        for ry in (356.0, 416.0, 476.0, 536.0, 596.0):
            idx += 1
            items.append((f"M4x20_{idx}", make_shcs(tb, (sx * 210.0, ry, 149.7), (0, 0, -1), "M4", 20.0)))
    add_group(top, tb, "ATC HGR15 Rails (10x M4x20 SHCS)", items)
    record("M4x20 SHCS (A2)", 10)

    # 13. ATC HGH15CA Carriages (4x) to Bent Rack: 16x M4x12 SHCS (A2)
    items = []
    idx = 0
    for sx in (-1, 1):
        for rx in (197.0, 223.0):
            for ry in (512.0, 538.0, 592.0, 618.0):
                idx += 1
                items.append((f"M4x12_{idx}", make_shcs(tb, (sx * rx, ry, 167.0), (0, 0, -1), "M4", 12.0)))
    add_group(top, tb, "ATC HGH15CA Carriages (16x M4x12 SHCS)", items)
    record("M4x12 SHCS (A2)", 16)

    # 14. ATC CY3B10 Sliders (2x) + 3.15mm Shims to Bent Rack: 8x M3x12 CSK Flush (A2)
    # Flush CSK from Z=164.0 upward so zero interference with HGH15CA top at Z=164.0
    items = []
    idx = 0
    for sx in (-1, 1):
        for rx in (202.0, 218.0):
            for ry in (537.5, 553.5):
                idx += 1
                items.append((f"M3x12_CSK_{idx}", make_csk(tb, (sx * rx, ry, 164.0), (0, 0, 1), "M3", 12.0)))
    add_group(top, tb, "ATC CY3B10 Sliders (8x M3x12 CSK Flush)", items)
    record("M3x12 CSK (A2)", 8)

    # 15. ATC Modular ISO20 Fork Pairs (7x) to Bent Rack: 14x M5x12 SHCS + M5 Nyloc (A2)
    items = []
    idx = 0
    for fx in (-168.0, -112.0, -56.0, 0.0, 56.0, 112.0, 168.0):
        for dx in (-9.0, 9.0):
            idx += 1
            items.append((f"M5x12_{idx}", make_shcs(tb, (fx + dx, 545.5, 207.7), (0, 0, -1), "M5", 12.0)))
            items.append((f"M5_Nyloc_{idx}", make_nut(tb, (fx + dx, 545.5, 200.15), (0, 0, -1), "M5")))
    add_group(top, tb, "ATC Fork Pairs (14x M5x12 SHCS + M5 Nyloc)", items)
    record("M5x12 SHCS (A2)", 14)
    record("M5 Nyloc Nut (A2)", 14)

    # 16. ATC Way Covers (2x) to CY3B10 Stepped Mounts: 8x M3x10 SHCS (A2)
    items = []
    idx = 0
    for sx in (-1, 1):
        for rx in (202.0, 216.0):
            for ry in (335.0, 616.0):
                idx += 1
                items.append((f"M3x10_{idx}", make_shcs(tb, (sx * rx, ry, 199.0), (0, 0, -1), "M3", 10.0)))
    add_group(top, tb, "ATC Way Covers (8x M3x10 SHCS)", items)
    record("M3x10 SHCS (A2)", 8)

    # 17. ATC Fixed Top Cover (2mm Alu 5052) to Y Splash Shields (6mm PC): 10x M5x16 SHCS + Washers + Nyloc (A2)
    items = []
    idx = 0
    # 4 rear holes at Y=701.8 (cover inner Y=700.8..702.8, rear shield Y=702.8..708.8)
    for rx in (-250.0, -85.0, 85.0, 250.0):
        idx += 1
        w_orig = (rx, 700.8 - 1.0, 251.0)
        items.append((f"M5_Washer_{idx}", make_washer(tb, w_orig, (0, 1, 0), "M5")))
        items.append((f"M5x16_{idx}", make_shcs(tb, w_orig, (0, 1, 0), "M5", 16.0)))
        items.append((f"M5_Nyloc_{idx}", make_nut(tb, (rx, 708.8, 251.0), (0, 1, 0), "M5")))
    # 6 side holes at X=±318 (cover inner X=±317..±319, side shield X=±319..±325)
    for sx in (-1, 1):
        for ry in (510.0, 590.0, 670.0):
            idx += 1
            w_orig = (sx * (317.0 - 1.0), ry, 251.0)
            items.append((f"M5_Washer_{idx}", make_washer(tb, w_orig, (sx, 0, 0), "M5")))
            items.append((f"M5x16_{idx}", make_shcs(tb, w_orig, (sx, 0, 0), "M5", 16.0)))
            items.append((f"M5_Nyloc_{idx}", make_nut(tb, (sx * 325.0, ry, 251.0), (sx, 0, 0), "M5")))
    add_group(top, tb, "ATC Top Cover (10x M5x16 SHCS + Washers + Nyloc)", items)
    record("M5x16 SHCS (A2)", 10)
    record("M5 Washer (A2)", 10)
    record("M5 Nyloc Nut (A2)", 10)

    print(f"Created '{ROOT_NAME}' with {top.occurrences.count} sub-groups. Timeline: {design.timeline.count}")
    print("\n=== NEW V6 FASTENER SUMMARY ===")
    for k, v in sorted(counts.items()):
        print(f"  {k:28s}: {v}")
