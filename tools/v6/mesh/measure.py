"""Read project checkpoints with Blender 5.3. Never saves a source scene.

blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
    -P tools/v6/mesh/measure.py -- /path/to/Astreline /path/to/output

The input directory contains V4/Astreline-V4.blend and the V6 scene files.
Only locally available checkpoints are measured. No DNA import is required.
"""
import csv
import hashlib
from pathlib import Path
import sys

import bpy
import numpy as np


def section(obj, v4):
    name = obj.name
    group = obj.users_collection[0].name
    if v4:
        if group.startswith("STUDIO"):
            return None
        if group.startswith(("01 ", "02 ", "03 ")):
            return "face"
        if group.startswith("04"):
            return "hair"
        if group.startswith(("05 ", "06 ", "07 ", "08 ")):
            return "body"
        if group.strip().endswith(("Sceptre", "Volutes")):
            return "staff_fx"
        return "wardrobe"
    if (group == "Astreline_Rig" or "Plateau" in group or "Atelier" in group
            or "Cibles" in group or name.startswith("C24 • Profondeur")):
        return None
    if group == "Astreline_LOD0" or name == "Astreline • Cils":
        return "face"
    if "Coiffure" in group or group.startswith(("12 •", "22 •")):
        return "hair"
    if group.startswith("17 • Corps"):
        return "body"
    if "Sceptre" in group or "Sortilège" in group:
        return "staff_fx"
    if group.startswith(("17 • Tenue", "18 •")) or group in ("Scene Collection", "Astreline"):
        return "underlayer"
    return "wardrobe"


def get_array(items, field, dtype, width=1):
    values = np.empty(len(items) * width, dtype)
    items.foreach_get(field, values)
    return values


def measure(scene_file):
    bpy.ops.wm.open_mainfile(filepath=str(scene_file), load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    v4 = scene_file.stem == "Astreline-V4"
    out = dict(scene=scene_file.name, mesh_objects=0, curves=0, vertices=0, polygons=0,
               quads=0, triangles=0, ngons=0, face=0, hair=0, body=0, underlayer=0,
               wardrobe=0, staff_fx=0, materials=0, nonfacial_or_unified_bones=0,
               head_rig_bones=0, faceboard_bones=0, head_vertices=0, head_polygons=0,
               head_quads=0, head_nonbasis_keys=0, head_displace_modifiers=0,
               head_lattice_modifiers=0, head_mask_modifiers=0,
               head_loop_sha256="", head_coordinates_sha256="")
    mats = set()
    points = None
    for obj in scene.objects:
        if obj.type == "ARMATURE":
            key = {"Astreline_head_rig": "head_rig_bones",
                   "Astreline_head_rig_faceboard": "faceboard_bones"}.get(
                       obj.name, "nonfacial_or_unified_bones")
            out[key] += len(obj.data.bones)
        if obj.type not in ("MESH", "CURVE"):
            continue
        category = section(obj, v4)
        if not category:
            continue
        mats.update(slot.material for slot in obj.material_slots if slot.material)
        if obj.type == "CURVE":
            out["curves"] += 1
            continue
        mesh = obj.data
        sizes = get_array(mesh.polygons, "loop_total", "<i4")
        out["mesh_objects"] += 1
        out["vertices"] += len(mesh.vertices)
        out["polygons"] += len(sizes)
        out["quads"] += int(np.sum(sizes == 4))
        out["triangles"] += int(np.sum(sizes == 3))
        out["ngons"] += int(np.sum(sizes > 4))
        out[category] += len(sizes)
        if obj.name in ("Tête • Astreline | peau continue", "head_lod0_mesh"):
            out["head_vertices"] = len(mesh.vertices)
            out["head_polygons"] = len(sizes)
            out["head_quads"] = int(np.sum(sizes == 4))
            if mesh.shape_keys:
                out["head_nonbasis_keys"] = len(mesh.shape_keys.key_blocks) - 1
            for mod in obj.modifiers:
                if mod.type in ("DISPLACE", "LATTICE", "MASK"):
                    out["head_" + mod.type.lower() + "_modifiers"] += 1
            loop = get_array(mesh.loops, "vertex_index", "<i4")
            points = get_array(mesh.vertices, "co", "<f4", 3).reshape((-1, 3))
            out["head_loop_sha256"] = hashlib.sha256(sizes.tobytes() + loop.tobytes()).hexdigest()
            out["head_coordinates_sha256"] = hashlib.sha256(points.tobytes()).hexdigest()
    out["materials"] = len(mats)
    assert out["polygons"] == out["triangles"] + out["quads"] + out["ngons"]
    return out, points


def write_csv(path, rows):
    if not rows:
        return
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def run(root, output):
    output.mkdir(parents=True, exist_ok=True)
    paths = sorted((root / "V4").glob("Astreline-V4.blend"))
    paths += sorted((root / "V6").glob("Astreline-V6*.blend"))
    if not paths:
        raise FileNotFoundError("No matching source scenes")
    rows, changes = [], []
    previous = None
    for file in paths:
        item, points = measure(file)
        rows.append(item)
        print(item["scene"], item["polygons"], flush=True)
        suffix = file.stem.removeprefix("Astreline-V6-C")
        if not suffix.isdigit() or points is None:
            continue
        step = int(suffix)
        signature = item["head_loop_sha256"]
        if previous is not None and step == previous[0] + 1 and signature == previous[1]:
            mm = np.linalg.norm(points - previous[2], axis=1) * 1000
            changes.append(dict(
                from_step=f"C{step-1:02d}", to_step=f"C{step:02d}", head_vertices=len(mm),
                moved_over_0_01_mm=int((mm > .01).sum()), mean_mm=round(float(mm.mean()), 4),
                p95_mm=round(float(np.quantile(mm, .95)), 4), max_mm=round(float(mm.max()), 4)))
        previous = step, signature, points
    write_csv(output / "v6-mesh.csv", rows)
    write_csv(output / "v6-mesh-displacement.csv", changes)


run(*(Path(p).resolve() for p in sys.argv[sys.argv.index("--") + 1:]))
