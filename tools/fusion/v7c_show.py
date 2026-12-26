"""Type_0_v7C: everything that is in the final design is shown; only what v7C replaces is hidden (the owner's wish, D-561).

    python -X utf8 tools/fusion/v7c_show.py check     # changes nothing; stops with FAIL if a part of the final design is hidden, or a replaced one shown
    python -X utf8 tools/fusion/v7c_show.py build     # switches on the groups that hold parts of the final design

A part is replaced if it has the attribute v7C/dropped (v7c_hide.py), or is one of OLD: v6.1's first cable chain brackets, already hidden in v6.1 (D-503)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from v7c_lib import COMMON, Fusion, say

DATA = COMMON + '\nOLD = {("Machine (unchanged)", n) for n in ("Body1 (15)", "Body1 (16)", "Body18")}\nBUILD = @@\n' + r'''
def run(_context):
    doc, D = design(); root = D.rootComponent; bad, on, off, turned_on = [], 0, 0, []
    for o in root.occurrences:
        gone = lambda b: bool(b.attributes.itemByName("v7C", "dropped")) or (o.component.name, b.name) in OLD
        keep = [b for b in o.component.bRepBodies if not gone(b)]
        if BUILD and keep and not o.isLightBulbOn: o.isLightBulbOn = True; turned_on.append(o.component.name)
        for b in o.component.bRepBodies:
            seen = b.isLightBulbOn and o.component.isBodiesFolderLightBulbOn and o.isLightBulbOn
            if seen and gone(b): bad.append("replaced, but shown: %s | %s" % (o.component.name, b.name))
            if not seen and not gone(b): bad.append("in the final design, but hidden: %s | %s" % (o.component.name, b.name))
            on += seen; off += not seen
        if o.childOccurrences.count: bad.append("group inside a group, not looked at: " + o.component.name)
    if root.bRepBodies.count: bad.append("bodies outside the groups")
    print(json.dumps(dict(result="FAIL" if bad else "PASS", bad=bad[:40], shown=on, hidden=off, turned_on=turned_on)))
'''

if __name__ == "__main__":
    build = sys.argv[1:] == ["build"]
    sys.exit(0 if say(Fusion().script(DATA.replace("@@", str(build)), read_only=not build)) else 1)
