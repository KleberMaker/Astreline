# Selected production code

[Guide and review images](../../../../docs/V6.md) · [Mesh measurements](../../../../docs/V6-Mesh.md)

These files document the operations behind the images. They cover separate stages of a larger production. The public wardrobe study plays without running any scripts.

- [C07](C07_field.py), [C08](C08_field.py), [C09](C09_field.py) and [C10](C10_field.py) expose the smooth displacement functions before sampling, local relaxation and rig updates. Pass an N × 3 NumPy array in millimetres, relative to the reference eye line, in the original face axes. Call `field(points)` to read the offsets. The results describe the intended field, so they can differ from [measured mesh displacements](../../../../docs/v6-mesh-displacement.csv).
- [C21](C21_Details.py) modifies cloth, trim and surface finish. [C22](C22_Ornements.py) places hair ornaments. [C23](C23_Mains.py) defines finger chains and the hand pose. These modules depend on the production collections and naming from preceding stages. They are included for inspection.
- [C24](C24_Sceptre.py) constructs a new staff without the earlier character. From Blender’s Python console, with an empty scene and the working directory at the root of the clone, run the snippet below. It creates a new collection in memory. Save a separate file if you want to keep it.

```python
import bpy, runpy
module = runpy.run_path("Projets/Astreline/V6/Sources/C24_Sceptre.py")
staff, grip, gem = module["build"](bpy.context.scene)
```

[Check the study and assets](../../../../tools/v6/check.py) · [Review the timing](../../../../docs/V6-Motion.md)
