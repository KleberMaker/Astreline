"""Read the released files in a clean Blender session. No files are saved.

blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python tools/check.py
"""
from collections import Counter
from pathlib import Path
import bpy
import bmesh

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "Projets/Astreline"
MODELS = ROOT / "assets/Modeles/Personnages/Astreline"
ACTION = ROOT / "assets/Animations/Personnages/Astreline/Astreline-Invocation-Action.blend"


def check_head(obj, version):
    """Count base faces, connected components and boundaries before subdivision."""
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    try:
        topology = Counter(len(face.verts) for face in bm.faces)
        unseen = set(bm.verts)
        islands = 0
        while unseen:
            islands += 1
            queue = [unseen.pop()]
            while queue:
                current = queue.pop()
                for edge in current.link_edges:
                    other = edge.other_vert(current)
                    if other in unseen:
                        unseen.remove(other)
                        queue.append(other)
        boundary = {e for e in bm.edges if e.is_boundary}
        edge_count = len(boundary)
        loops = 0
        while boundary:
            loops += 1
            queue = [boundary.pop()]
            while queue:
                for v in queue.pop().verts:
                    for e in v.link_edges:
                        if e in boundary:
                            boundary.remove(e)
                            queue.append(e)
        print(f"  Head: {len(bm.verts):,} vertices, {topology[4]:,} quads, "
              f"{topology[3]} triangles, {islands} component(s), "
              f"{loops} boundary group(s), {edge_count} boundary edges.")
        assert islands == 1
        if version == 2:
            assert topology == {4: 31490, 3: 416}
        else:
            assert topology == {4: 18564}
            assert loops == 4 and edge_count == 336
            assert not any(e for e in bm.edges if not (e.is_boundary or e.is_manifold))
            assert len(obj.data.shape_keys.key_blocks) == 11
    finally:
        bm.free()


def read(file, version):
    print(f"Reading {file.relative_to(ROOT).as_posix()}", flush=True)
    bpy.ops.wm.open_mainfile(filepath=str(file), load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    assert not bpy.data.libraries, "Unexpected linked library"
    missing = [image.filepath for image in bpy.data.images
               if image.source == 'FILE' and not image.packed_file and image.filepath
               and not Path(bpy.path.abspath(image.filepath)).is_file()]
    assert not missing, missing
    rigs = [obj for obj in scene.objects if obj.type == "ARMATURE"]
    if version == 1:
        assert not rigs
        return scene, None
    assert len(rigs) == 1 and len(rigs[0].data.bones) == 74
    head = next(o for o in scene.objects if o.type == "MESH" and o.name.startswith("Tête")
                and len(o.data.polygons) > 18000)
    check_head(head, version)
    return scene, rigs[0]


def movement(scene, rig):
    result = []
    for frame in (1, 17, 38, 42, 59, 72, 73, 81, 98, 109, 119, 125, 144):
        scene.frame_set(frame)
        for bone in ("Pied.L", "Pied.R", "Main.R", "Main.L", "Index.03.L",
                     "Auriculaire.03.L", "Pouce.03.R", "Œil.L", "Œil.R", "Tête", "Tresse.07"):
            result.append(rig.pose.bones[bone].matrix.translation.copy())
    return result


def main():
    read(PROJECT / "V1/Astreline.blend", 1)
    read(MODELS / "Astreline-Asset.blend", 1)
    orbit, _ = read(PROJECT / "Travelling/Astreline-Travelling.blend", 1)
    assert (orbit.frame_start, orbit.frame_end, orbit.render.fps) == (1, 192, 24)
    for v in (2, 3, 4):
        read(PROJECT / f"V{v}/Astreline-V{v}.blend", v)
        read(MODELS / f"Revisions/V{v}/Astreline-V{v}-Asset.blend", v)
    shot, rig = read(PROJECT / "V5/Astreline-V5.blend", 5)
    assert (shot.frame_start, shot.frame_end, shot.render.fps) == (1, 144, 24)
    assert (shot.render.resolution_x, shot.render.resolution_y) == (2160, 3840)
    assert sorted(m.frame for m in shot.timeline_markers if m.camera) == [1, 73]
    for frame in (1, 42, 72, 73, 119, 144):
        shot.frame_set(frame)
        assert shot.camera.name.startswith("A" if frame <= 72 else "B")
    original = movement(shot, rig)
    scene, rig = read(MODELS / "Revisions/V4/Astreline-V4-Asset.blend", 4)
    with bpy.data.libraries.load(str(ACTION), assets_only=True, link=False) as (src, dst):
        dst.actions = list(src.actions)
    action, = dst.actions
    assert tuple(action.frame_range) == (1.0, 144.0)
    rig.animation_data_create()
    rig.animation_data.action = action
    rig.animation_data.action_slot = action.slots[0]
    applied = movement(scene, rig)
    delta = max((a - b).length for a, b in zip(original, applied, strict=True))
    print(f"V5 action on V4: maximum sampled bone position difference {1000 * delta:.5f} mm")
    assert delta < 0.0005
    print("PASS: six scenes, four character assets and one animation action.")


if __name__ == "__main__":
    main()
