"""Verify the shipped V6 Blender study and the independent asset files."""
from pathlib import Path
import runpy
import bpy
import numpy as np

repo = Path(__file__).resolve().parents[2]
v6 = repo / 'Projets/Astreline/V6'
for i in range(7, 11):
    field = runpy.run_path(str(v6 / 'Sources' / f'C{i:02d}_field.py'))['field']
    x = np.array([[23., -64., 91.], [50., -82., 59.], [-23., -64., 91.]])
    offset = field(x)
    assert offset.shape == x.shape and np.isfinite(offset).all()
    print('Stage', i, 'example displacement (mm)', offset[0])

for suffix, kind, expected in [('C21-Matieres', 'materials', 19), ('C23-Pose', 'actions', 1),
                               ('C24-Invocation', 'actions', 1), ('C24-Sceptre', 'collections', 1)]:
    path, = (repo / 'assets').rglob(f'Astreline-V6-{suffix}.blend')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(str(path), link=False, assets_only=True) as (src, dst):
        names = getattr(src, kind)
        assert len(names) == expected, (path, names)
        setattr(dst, kind, names)
    items = getattr(dst, kind)
    if kind == 'collections':
        bpy.context.scene.collection.children.link(items[0])
        assert len(items[0].all_objects) == 123
    if kind == 'actions':
        assert tuple(items[0].frame_range) == (1, 132)
    assert all(not x.library for x in items)
    assert all(not x.library for x in bpy.data.objects)
    assert all(i.packed_file for i in bpy.data.images if i.source == 'FILE')
    print(path.name, kind, expected)

bpy.ops.wm.read_factory_settings(use_empty=True)
builder = runpy.run_path(str(v6 / 'Sources/C24_Sceptre.py'))
staff, grip, gem = builder['build'](bpy.context.scene)
assert len(staff.all_objects) == 123

bpy.ops.wm.open_mainfile(filepath=str(v6 / 'Astreline-V6-C24-Wardrobe.blend'), load_ui=False, use_scripts=False)
sc = bpy.context.scene
assert (sc.frame_start, sc.frame_end, sc.render.fps) == (1, 132, 24)
assert len(bpy.data.libraries) == 1
lib = bpy.data.libraries[0]
assert Path(bpy.path.abspath(lib.filepath)).resolve() == (v6 / 'C24-Geometry.blend').resolve()
assert not any(item.is_missing for item in bpy.data.meshes)
assert all(i.packed_file for i in bpy.data.images if i.source == 'FILE')
assert len([o for o in sc.objects if o.type == 'CAMERA']) >= 5
rig = sc.objects['C23 • Corps et tenue']
grip = sc.objects['C24 • Prise du sceptre']
gem = sc.objects['C24 • Éclat de paume']
assert len(rig.pose.bones) == 93 and grip.parent == rig and grip.parent_bone == 'Main.R'
samples = []
for f in range(1, 133):
    sc.frame_set(f)
    samples.append((grip.matrix_world.translation.z, gem.matrix_world.translation.z))
peaks = np.argmax(samples, axis=0) + 1
print('Grip and spell peak frames', peaks, 'Objects', len(sc.objects))
assert tuple(peaks) == (79, 74)
print('V6 checks passed')
