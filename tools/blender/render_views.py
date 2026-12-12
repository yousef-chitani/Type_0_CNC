"""F12 Cycles renders of the task-36 cameras, one deferred job per MCP call (Blender 5.3 UI).

After tools/blender/render_setup.py has run in the same Blender session:

    exec(open(r"D:/Repos/Type_0_CNC/tools/blender/render_views.py").read())
    render("hero_low", r"D:/Repos/Type_0_CNC/docs/img/renders/v6_hero_low.png", samples=256)
    # the MCP then polls check_is_finished() -> {"file", "seconds"} (None while busy)

Uses bpy.ops.render.render('INVOKE_DEFAULT') so Blender's UI stays responsive; never a
blocking EXEC_DEFAULT render over the MCP for finals (render_stills() blocks, for quick checks).
"""
import os
import time

import bpy

_STATE = {"done": False, "cancelled": False, "t0": 0.0, "file": ""}


def _on_complete(_scene, _depsgraph=None):
    _STATE["done"] = True


def _on_cancel(_scene, _depsgraph=None):
    _STATE["cancelled"] = True


def _clear_handlers():
    for lst in (bpy.app.handlers.render_complete, bpy.app.handlers.render_cancel):
        for h in list(lst):
            if getattr(h, "__name__", "") in ("_on_complete", "_on_cancel"):
                lst.remove(h)


def render(view: str, out: str, samples: int = 256, percent: int = 100) -> None:
    set_view(view)  # from render_setup.py
    sc = bpy.context.scene
    sc.cycles.samples = samples
    sc.render.resolution_percentage = percent
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if os.path.exists(out):
        os.remove(out)
    sc.render.filepath = out
    _clear_handlers()
    bpy.app.handlers.render_complete.append(_on_complete)
    bpy.app.handlers.render_cancel.append(_on_cancel)
    _STATE.update(done=False, cancelled=False, t0=time.time(), file=out)
    bpy.ops.render.render("INVOKE_DEFAULT", write_still=True)


def render_stills(out_dir: str, views=None, samples: int = 64, percent: int = 50, prefix: str = "r2_") -> list:
    """Queue stills on a Blender timer and return at once; count the PNGs from the shell.
    (A batch in the MCP call itself runs into its 5 min limit.) Blender's UI is busy meanwhile."""
    todo = list(views or VIEWS)
    os.makedirs(out_dir, exist_ok=True)

    def _next():
        if not todo:
            return None
        view, sc = todo.pop(0), bpy.context.scene
        set_view(view)  # from render_setup.py
        sc.cycles.samples = samples
        sc.render.resolution_percentage = percent
        sc.render.filepath = os.path.join(out_dir, "%s%s.png" % (prefix, view))
        t0 = time.time()
        bpy.ops.render.render(write_still=True)
        print("still", view, round(time.time() - t0, 1), "s")
        return 0.5 if todo else None

    bpy.app.timers.register(_next, first_interval=4.0)
    return list(todo)


def render_animation(view: str, out_dir: str, samples: int = 128, percent: int = 100) -> None:
    """PNG frames f####.png into out_dir. Returns at once: count the files from the shell, then
    ffmpeg -framerate 24 -i f%04d.png -c:v libx264 -crf 18 -pix_fmt yuv420p out.mp4"""
    set_view(view)  # from render_setup.py
    sc = bpy.context.scene
    sc.cycles.samples = samples
    sc.render.resolution_percentage = percent
    os.makedirs(out_dir, exist_ok=True)
    for f in os.listdir(out_dir):
        if f.endswith(".png"):
            os.remove(os.path.join(out_dir, f))
    sc.render.filepath = os.path.join(out_dir, "f####")
    sc.render.image_settings.file_format = "PNG"
    n = sc.frame_end - sc.frame_start + 1
    _clear_handlers()
    bpy.app.handlers.render_cancel.append(_on_cancel)
    _STATE.update(done=False, cancelled=False, t0=time.time(), file=out_dir, frames=n)
    bpy.ops.render.render("INVOKE_DEFAULT", animation=True)


def check_is_finished():
    if "frames" in _STATE:  # animation: > 5 min, the MCP would time out; watch out_dir instead
        return {"started": True, "dir": _STATE["file"], "frames": _STATE["frames"]}
    if _STATE["cancelled"]:
        _clear_handlers()
        return {"file": None, "cancelled": True, "seconds": round(time.time() - _STATE["t0"], 1)}
    if _STATE["done"] and os.path.exists(_STATE["file"]):
        _clear_handlers()
        return {"file": _STATE["file"], "seconds": round(time.time() - _STATE["t0"], 1)}
    return None
