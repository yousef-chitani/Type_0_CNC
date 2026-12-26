"""Saves Type_0_v7C (and only that document) with a version note, and prints its version and saved state.

    python -X utf8 tools/fusion/v7c_save.py "note"      # without a note: only says how it stands

Right after a save the number may still be the old one: run it again without a note."""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "twin"))
from fusion_export import Fusion

SCRIPT = r'''
import adsk.core, json
def run(_context):
    app = adsk.core.Application.get(); note = %(note)r
    doc = next(d for d in app.documents if d.name.split(" v")[0] == "Type_0_v7C")
    if note and doc.isModified: assert doc.save(note)
    print(json.dumps({d.name: dict(version=d.dataFile.versionNumber if d.dataFile else None, unsaved=d.isModified) for d in app.documents}))
'''
if __name__ == "__main__":
    print(Fusion().script(SCRIPT % dict(note=" ".join(sys.argv[1:])), read_only=len(sys.argv) < 2))
