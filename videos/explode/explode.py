"""Animated exploded view of a CAD assembly, rendered in Blender.

    python explode.py plans/coffee_machine.json --check            # validate, no render
    python explode.py plans/coffee_machine.json --still 6.0        # one frame, PNG
    python explode.py plans/coffee_machine.json --contact 8        # 8 stills in one sheet
    python explode.py plans/coffee_machine.json --render           # the whole animation, MP4
    ... --scale 0.25 --samples 16                                   # fast draft

Runs on the `bpy` module (Blender as a Python package, its own venv - see
README), so no Blender UI and no GPU are needed; Cycles renders on the CPU.

The model comes from step2glb.py, the choreography from a plan (plan.py). Steps
can be anchored to narration cues, exactly like the Manim scenes, so this output
drops into the same mux.sh as a Manim render.

What makes CAD look like a product shot rather than a CAD screenshot, in order
of effect: real materials (not the CAD colour), soft large area lights, a
reflective floor, and the bevel shader - a render-time rounding of hard CAD
edges, so they catch a highlight the way every real part does. None of that is
polygon count; step2glb's tessellation only has to be fine enough not to facet.
"""
import argparse
import math
import pathlib
import subprocess
import sys

import warnings

import bpy
from mathutils import Matrix, Vector

# Blender 5 warns that `use_nodes` goes away in 6.0; it is still required in 5.x.
warnings.filterwarnings("ignore", message=".*use_nodes.*", category=DeprecationWarning)

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plan as P  # noqa: E402

UNITS = {"mm": 0.001, "cm": 0.01, "m": 1.0, "in": 0.0254}
BG = (0.0035, 0.0045, 0.006)                  # the channel's #0B0F14, linear

# name: Principled BSDF inputs. Keep the list short - a plan picks from it.
MATERIALS = {
    "plastic_black":  {"Base Color": (0.012, 0.012, 0.014), "Roughness": 0.38},
    "plastic_white":  {"Base Color": (0.80, 0.80, 0.78), "Roughness": 0.35},
    "plastic_yellow": {"Base Color": (0.80, 0.55, 0.08), "Roughness": 0.40},
    "plastic_clear":  {"Base Color": (0.90, 0.95, 1.00), "Roughness": 0.08,
                       "Transmission Weight": 1.0, "IOR": 1.49},
    "glass":          {"Base Color": (1.0, 1.0, 1.0), "Roughness": 0.0,
                       "Transmission Weight": 1.0, "IOR": 1.45},
    # optical glass reads as nothing on a dark set; a faint tint and coat give it edges
    "lens_glass":     {"Base Color": (0.80, 0.92, 1.00), "Roughness": 0.02,
                       "Transmission Weight": 1.0, "IOR": 1.52, "Coat Weight": 0.6},
    "steel_brushed":  {"Base Color": (0.62, 0.62, 0.62), "Metallic": 1.0, "Roughness": 0.28,
                       "Anisotropic": 0.6},
    "aluminium":      {"Base Color": (0.91, 0.92, 0.92), "Metallic": 1.0, "Roughness": 0.22},
    "brass":          {"Base Color": (0.89, 0.68, 0.35), "Metallic": 1.0, "Roughness": 0.25},
    "rubber_red":     {"Base Color": (0.45, 0.06, 0.03), "Roughness": 0.65},
    "rubber_black":   {"Base Color": (0.02, 0.02, 0.02), "Roughness": 0.75},
    "paint_red":      {"Base Color": (0.55, 0.04, 0.03), "Roughness": 0.30, "Coat Weight": 1.0},
}
BEVEL_M = 0.0006                              # 0.6 mm render-time edge rounding


# ---------------------------------------------------------------- scene setup
def load_model(path, units):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=path)
    imported = list(bpy.data.objects)
    root = bpy.data.objects.new("MODEL", None)
    bpy.context.scene.collection.objects.link(root)
    for o in imported:
        if o.parent is None:
            o.parent = root
    root.scale = (UNITS[units],) * 3
    bpy.context.view_layer.update()
    lo, hi = bbox(meshes())
    root.location = Vector((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z))
    bpy.context.view_layer.update()
    return root


def meshes():
    return [o for o in bpy.data.objects if o.type == "MESH"]


def bbox(objs, extra=None):
    """World AABB of objects; `extra` maps name -> world offset to apply first."""
    lo = Vector((math.inf,) * 3)
    hi = Vector((-math.inf,) * 3)
    for o in objs:
        d = Vector(extra.get(o.name, (0, 0, 0))) if extra else Vector()
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c) + d
            lo = Vector(map(min, lo, w))
            hi = Vector(map(max, hi, w))
    return lo, hi


def principled(mat):
    return next(n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def own_material(o, spec):
    """Every object gets its own material: ghosting one part must not ghost the
    others that happened to share a CAD colour."""
    src = o.data.materials[0] if o.data.materials else None
    mat = src.copy() if src else bpy.data.materials.new(o.name)
    mat.name = f"m_{o.name}"
    mat.use_nodes = True
    bsdf = principled(mat)
    if spec in MATERIALS:
        for k, v in MATERIALS[spec].items():
            bsdf.inputs[k].default_value = (*v, 1.0) if k == "Base Color" else v
    else:                                       # keep the CAD colour, make it read as plastic
        bsdf.inputs["Roughness"].default_value = 0.42
    if bsdf.inputs["Transmission Weight"].default_value < 0.5:
        bev = mat.node_tree.nodes.new("ShaderNodeBevel")
        bev.inputs["Radius"].default_value = BEVEL_M
        mat.node_tree.links.new(bev.outputs["Normal"], bsdf.inputs["Normal"])
    o.data.materials.clear()
    o.data.materials.append(mat)
    return mat


def material_for(name, table):
    """Exact name first, then the first fnmatch pattern ("ball_*") that fits."""
    if name in table:
        return table[name]
    import fnmatch
    return next((v for k, v in table.items() if fnmatch.fnmatchcase(name, k)), None)


def stage(size, centre):
    sc = bpy.context.scene
    world = bpy.data.worlds.new("world")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (*BG, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
    sc.world = world

    floor_mat = bpy.data.materials.new("floor")
    floor_mat.use_nodes = True
    b = principled(floor_mat)
    b.inputs["Base Color"].default_value = (0.010, 0.012, 0.015, 1)
    b.inputs["Roughness"].default_value = 0.32    # a soft reflection, not a mirror
    bpy.ops.mesh.primitive_plane_add(size=size * 40, location=(0, 0, 0))
    bpy.context.object.name = "floor"
    bpy.context.object.data.materials.append(floor_mat)

    # key, fill, rim - big soft sources sized to the model, aimed at its centre
    # high elevations keep the sources out of the floor reflection
    for name, az, el, dist, power, sz in [("key", -35, 60, 3.0, 1400, 1.8),
                                          ("fill", 70, 45, 3.5, 350, 2.5),
                                          ("rim", 175, 50, 3.0, 1100, 1.2)]:
        light = bpy.data.lights.new(name, "AREA")
        light.energy = power * size ** 2
        light.size = sz * size
        ob = bpy.data.objects.new(name, light)
        sc.collection.objects.link(ob)
        ob.location = centre + sph(az, el, dist * size)
        aim(ob, centre)


def sph(az_deg, el_deg, r):
    az, el = math.radians(az_deg), math.radians(el_deg)
    return Vector((r * math.cos(el) * math.sin(az), -r * math.cos(el) * math.cos(az), r * math.sin(el)))


def aim(ob, target):
    ob.rotation_euler = (target - ob.location).to_track_quat("-Z", "Y").to_euler()


def camera(cam_cfg, lo, hi, res, duration, fps):
    sc = bpy.context.scene
    centre = (lo + hi) / 2
    radius = (hi - lo).length / 2 * cam_cfg["fit"]
    data = bpy.data.cameras.new("cam")
    data.lens = 50
    cam = bpy.data.objects.new("cam", data)
    sc.collection.objects.link(cam)
    sc.camera = cam
    # fit the bounding sphere into the narrower field of view
    aspect = res[0] / res[1]
    fov = data.angle if aspect >= 1 else 2 * math.atan(math.tan(data.angle / 2) * aspect)
    dist = radius / math.sin(fov / 2)

    pivot = bpy.data.objects.new("cam_pivot", None)
    sc.collection.objects.link(pivot)
    pivot.location = centre
    cam.parent = pivot
    cam.location = sph(cam_cfg["azimuth"], cam_cfg["elevation"], dist)
    aim_local = Vector((0, 0, 0))
    cam.rotation_euler = (aim_local - cam.location).to_track_quat("-Z", "Y").to_euler()
    data.clip_end = dist * 10
    if cam_cfg["orbit"]:
        pivot.rotation_euler = (0, 0, 0)
        pivot.keyframe_insert("rotation_euler", frame=1)
        pivot.rotation_euler = (0, 0, math.radians(cam_cfg["orbit"]))
        pivot.keyframe_insert("rotation_euler", frame=round(duration * fps) + 1)
        for fc in action_fcurves(pivot):
            for k in fc.keyframe_points:
                k.interpolation = "LINEAR"
    return cam


def action_fcurves(ob):
    """F-curves of an object's action - Blender 4.4+ moved them into layered slots."""
    act = ob.animation_data.action
    if hasattr(act, "fcurves") and len(act.fcurves):
        return list(act.fcurves)
    out = []
    for layer in getattr(act, "layers", []):
        for strip in layer.strips:
            for bag in strip.channelbags:
                out += list(bag.fcurves)
    return out


# ---------------------------------------------------------------- choreography
def animate(plan, hits, size):
    fps = plan["fps"]
    frame = lambda t: round(t * fps) + 1  # noqa: E731
    objs = {o.name: o for o in bpy.data.objects}
    base = {n: objs[n].matrix_world.copy() for h in hits.values() for n in h}
    total = {n: Vector() for n in base}
    alpha = {}

    for s in plan["steps"]:
        f0, f1 = frame(s["at"]), frame(s["at"] + s["dur"])
        for n in hits[s["i"]]:
            o = objs[n]
            if "move" in s:
                o.matrix_world = Matrix.Translation(total[n]) @ base[n]
                o.keyframe_insert("location", frame=f0)
                total[n] += Vector(s["move"]) * s["dist"] * size
                o.matrix_world = Matrix.Translation(total[n]) @ base[n]
                o.keyframe_insert("location", frame=f1)
            else:
                for mat in o.data.materials:
                    inp = principled(mat).inputs["Alpha"]
                    inp.default_value = alpha.get(n, 1.0)
                    inp.keyframe_insert("default_value", frame=f0)
                    inp.default_value = s["ghost"]
                    inp.keyframe_insert("default_value", frame=f1)
                alpha[n] = s["ghost"]
    return {n: tuple(v) for n, v in total.items() if v.length > 0}


def no_nesting(hits):
    """Moving a node and one of its descendants would double-apply the parent's
    offset to the child - refuse rather than render something subtly wrong."""
    named = {n for h in hits.values() for n in h}
    for n in named:
        p = bpy.data.objects[n].parent
        while p is not None:
            if p.name in named:
                raise P.PlanError(f"{n!r} and its parent {p.name!r} are both in the plan - "
                                  "explode the parent or the child, not both")
            p = p.parent


def overlaps(final):
    """Moved parts whose boxes still intersect at the end. A warning, not an
    error: a part legitimately inside another (heater under a plate) overlaps
    in its box but not in reality."""
    objs = [o for o in meshes() if o.name in final]
    boxes = {o.name: bbox([o], final) for o in objs}
    out = []
    names = sorted(boxes)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if final[a] == final[b]:            # moved together, e.g. a gear and its shaft
                continue
            (al, ah), (bl, bh) = boxes[a], boxes[b]
            if all(al[k] < bh[k] and bl[k] < ah[k] for k in range(3)):
                out.append((a, b))
    return out


# ---------------------------------------------------------------- render
def pick_device(want):
    """'auto': the first GPU backend Cycles finds, else CPU. Returns what it chose.

    On a CPU, a 1080x1920 frame at 64 samples is about a minute; an RTX-class GPU
    with OptiX does the same in seconds - the difference between a test render and
    an overnight job.
    """
    if want == "CPU":
        return "CPU"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for backend in ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL"):
        try:
            prefs.compute_device_type = backend
        except TypeError:                         # backend not built into this Blender
            continue
        prefs.get_devices()
        gpus = [d for d in prefs.devices if d.type == backend]
        if gpus:
            for d in prefs.devices:
                d.use = d.type == backend
            return f"GPU ({backend}: {', '.join(d.name for d in gpus)})"
    if want == "GPU":
        raise SystemExit("--device GPU: no GPU backend found")
    return "CPU"


def configure(plan, scale, samples, engine, device="auto"):
    sc = bpy.context.scene
    sc.render.engine = engine or plan["engine"]
    sc.render.resolution_x, sc.render.resolution_y = plan["resolution"]
    sc.render.resolution_percentage = round(scale * 100)
    sc.render.fps = plan["fps"]
    sc.frame_start = 1
    sc.frame_end = round(plan["duration"] * plan["fps"]) + 1
    if sc.render.engine == "CYCLES":
        chosen = pick_device(device)
        sc.cycles.device = "CPU" if chosen == "CPU" else "GPU"
        print(f"cycles device: {chosen}")
        sc.cycles.samples = samples or plan["samples"]
        sc.cycles.use_denoising = True
        # Every ghosted wall is two faces, so a few walls in a row pass the default
        # of 8 transparent hits, after which a ray stops and renders black. 64
        # costs nothing where nothing is transparent. (A ghosted part in front of
        # the dark backdrop still LOOKS dark - that is the backdrop, not this.)
        sc.cycles.transparent_max_bounces = 64
    sc.render.image_settings.file_format = "PNG"


def render_still(t, out):
    sc = bpy.context.scene
    sc.frame_set(round(t * sc.render.fps) + 1)
    sc.render.filepath = str(out)
    bpy.ops.render.render(write_still=True)
    print(f"wrote {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="validate the plan against the model, no render")
    mode.add_argument("--still", type=float, metavar="SECONDS")
    mode.add_argument("--contact", type=int, metavar="N", help="N evenly spaced stills tiled into one sheet")
    mode.add_argument("--render", action="store_true", help="every frame, then ffmpeg -> MP4")
    ap.add_argument("--out", help="output file (default: renders/<plan>...)")
    ap.add_argument("--scale", type=float, default=1.0, help="resolution scale, 0.25 for drafts")
    ap.add_argument("--samples", type=int)
    ap.add_argument("--engine", choices=["CYCLES", "BLENDER_EEVEE", "BLENDER_WORKBENCH"])
    ap.add_argument("--device", choices=["auto", "CPU", "GPU"], default="auto")
    ap.add_argument("--strict", action="store_true", help="--check: overlaps are errors")
    a = ap.parse_args()

    plan = P.load(a.plan)
    load_model(plan["model"], plan["units"])
    names = [o.name for o in bpy.data.objects if o.name != "MODEL"]
    hits = P.match(plan["steps"], names)
    no_nesting(hits)
    lo, hi = bbox(meshes())
    size = max(hi - lo)
    n_parts = len(meshes())

    for o in meshes():
        own_material(o, material_for(o.name, plan.get("materials", {})))
    final = animate(plan, hits, size)
    # animate() leaves every part at its LAST keyed position; go back to frame 1
    # before measuring, or the camera fit counts every offset twice.
    bpy.context.scene.frame_set(1)
    bpy.context.view_layer.update()
    flo, fhi = bbox(meshes(), final)
    stage(size, (flo + fhi) / 2)
    camera(plan["camera"], flo, fhi, plan["resolution"], plan["duration"], plan["fps"])
    configure(plan, a.scale, a.samples, a.engine, a.device)

    print(f"model {n_parts} parts, {size * 1000:.0f} mm largest, "
          f"{len(plan['steps'])} steps, {plan['duration']:.2f} s at {plan['fps']} fps")
    below = [n for n, d in final.items() if bbox([bpy.data.objects[n]], final)[0].z < -1e-6]
    if below:
        print(f"warning: below the floor at the end: {', '.join(below)}")
    ov = overlaps(final)
    for x, y in ov:
        print(f"warning: still overlapping at the end: {x} / {y}")

    stem = pathlib.Path(a.plan).stem
    renders = HERE / "renders"
    renders.mkdir(exist_ok=True)
    if a.check:
        print("check ok" if not ov else f"check: {len(ov)} overlap warning(s)")
        return 1 if (a.strict and ov) else 0
    if a.still is not None:
        render_still(a.still, a.out or renders / f"{stem}_{a.still:05.2f}s.png")
    elif a.contact:
        n = a.contact
        frames = []
        for i in range(n):
            t = plan["duration"] * i / (n - 1) if n > 1 else 0.0
            f = renders / f"_contact_{i:02d}.png"
            render_still(t, f)
            frames.append(f)
        out = a.out or renders / f"{stem}_contact.png"
        cols = min(n, 4)
        rows = math.ceil(n / cols)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(renders / "_contact_%02d.png"),
                        "-vf", f"tile={cols}x{rows}", "-frames:v", "1", str(out)], check=True)
        for f in frames:
            f.unlink()
        print(f"wrote {out}")
    else:
        seq = renders / f"{stem}_frames"
        seq.mkdir(exist_ok=True)
        bpy.context.scene.render.filepath = str(seq / "f_")
        bpy.ops.render.render(animation=True)
        out = a.out or renders / f"{stem}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(plan["fps"]),
                        "-start_number", "1", "-i", str(seq / "f_%04d.png"),
                        "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(out)], check=True)
        print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
