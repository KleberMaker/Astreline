[Astreline](../README.md) / [V1–V5 mesh atlas](Mesh.md) / **V4 and V6**

# What changed under the surface?

Astreline’s V6 face kept exactly the same polygon connections through **24 checkpoints**. One revision moved almost the entire head. Later work could concentrate on a few millimetres at each lip corner. Most of the extra geometry in the finished character went into clothing.

[See all 36 scene measurements](v6-mesh.csv) · [Compare successive sculpts](v6-mesh-displacement.csv) · [Inspect the measurement script](../tools/v6/mesh/measure.py)

## How broad was each edit?

[![Four head maps show changes around the eyes, then across the head, along the jaw and finally at the corners of the mouth.](images/v6/mesh/changes.jpg)](images/v6/mesh/changes.jpg)

Each map shows the **distance** each base vertex moved between saves. Blue marks little or no movement. Warm colours mark the largest displacements **within that panel**. Each panel has its own maximum so that small lip edits remain visible. Read the numbers below for comparisons between panels.

| Change | What to look at | Vertices moving over 0.01 mm | Mean over the whole head | Largest movement |
| --- | --- | ---: | ---: | ---: |
| C02 → C03 | Socket rims and upper cheeks | 14,695 | 0.931 mm | 6.41 mm |
| C06 → C07 | Temples, ears, cheeks and neck moving together | 23,669 | 5.152 mm | 15.63 mm |
| C08 → C09 | Lower edge of the jaw, clear of the chin tip | 1,218 | 0.078 mm | 7.95 mm |
| C09 → C10 | The two corners where the lips meet | 3,294 | 0.193 mm | 3.94 mm |

C07 addressed a specific criticism. The brow, cheekbones and jaw looked as if they had been adjusted independently. **98.4%** of head vertices crossed the threshold in that pass. The jaw correction at C09 touched **5.1%** by the same measure. It is possible to make a conspicuous change to a silhouette with a small average displacement. These distances measure the scope of each edit. They cannot establish likeness or tell which direction the surface moved.

## A new head, then a stable layout

[![Front and profile wireframes of V4, the C01 head, the C10 sculpt and the C16 portrait.](images/v6/mesh/heads.jpg)](images/v6/mesh/heads.jpg)

V4 retained the integrated ears built in V3. V6 started from a MetaHuman LOD0 head. Compare the forehead grid, the loops surrounding the eyelids and the connection between jaw and ear. The two builds have different vertex numbering, so the displacement comparison starts inside V6.

| Main head surface | V4 | V6 C01 through C24 |
| --- | ---: | ---: |
| Base vertices | 18,730 | 24,049 |
| Base polygons, all quads | 18,564 | 24,002 |
| Shape keys excluding Basis | 10 | 737 |

Shape keys count stored deformations. Several can combine to produce a single expression. The count alone says little about how the face performs.

[![Matched wire close-ups of the eye socket and mouth. The lip corners project farther and the upper lip acquires a more defined outline.](images/v6/mesh/loops.jpg)](images/v6/mesh/loops.jpg)

**Follow the upper eyelid from C01 to C16.** The opening becomes larger. Follow the line between the lips and notice how it turns at the corners. The ordered polygon loops match throughout V6, even as these contours change.

The saved base coordinates also match from C10 through C24. That explains the zeros in the displacement CSV. Six displacement modifiers are present at C10. A lattice appears at C14, a second at C16 and a mask at C17. Blender can therefore change the visible result without rewriting the base vertex coordinates.

## From fitting to performance

[![At a common world scale, V4 holds a staff. C17 and C20 show the new body in a T-pose. At C24 the robe opens out as the hand rises.](images/v6/mesh/bodies.jpg)](images/v6/mesh/bodies.jpg)

The V4 figure stands taller at the same scene scale. The C24 staff rises farther above the head. C17 and C20 isolate how the new costume changes the shoulders and leg silhouette while the arms stay level. C24 shows the dressed rig at frame 77, with the floating spell hidden for this view.

[![The V4 wardrobe, C18 fitted suit, C19 outer panels and C20 hardware, with matching belt-height close-ups.](images/v6/mesh/wardrobe.jpg)](images/v6/mesh/wardrobe.jpg)

At C18 the fitted suit already contains **221,808 polygons** across four meshes. The seam and piping geometry is visible even on neutral clay. At C19 the overskirt and belts sit over that suit. C20 adds the thigh hardware, decorative settings and shoulder pieces. The waist views use a fixed camera, so the different belt heights remain visible.

| Saved stage | Source polygons | Mesh objects | Assigned materials | What changed |
| --- | ---: | ---: | ---: | --- |
| V4 | 589,872 | 1,045 | 56 | Previous dressed character and staff |
| C01 | 32,231 | 9 | 9 | New face assembly |
| C06 | 93,445 | 64 | 12 | Hair and portrait clothing |
| C11 | 133,537 | 70 | 15 | Separate brow geometry |
| C12–C16 | 340,663 | 93 | 17 | Sculpted hair, followed by portrait revisions |
| C17 | 355,523 | 96 | 23 | Body, nails and fitting layer |
| C18 | 572,323 | 99 | 26 | Fitted suit replaces the test layer |
| C19 | 788,559 | 377 | 40 | Outer layers and 59-bone textile armature |
| C20–C21 | 997,017 | 532 | 45 | Hardware, then textile and finish work |
| C22–C23 | 1,009,439 | 557 | 45 | Hair ornaments, then the 93-bone body and clothing rig |
| C24 | 1,069,872 | 684 | 58 | Staff and hand effect |

Two useful controls are **C20 → C21** and **C22 → C23**. The first changes the way the cloth catches the light while the polygon and material counts stay fixed. The second extends the rig while keeping the same polygon count. Motion and surface quality both need their own visual checks.

## Where the extra 480,000 polygons went

| Group | V4 | V6 C24 | Difference |
| --- | ---: | ---: | ---: |
| Face, eyes and mouth | 82,064 | 73,031 | −9,033 |
| Hair and attached ornaments | 171,108 | 277,238 | +106,130 |
| Body, hands and feet | 53,290 | 9,852 | −43,438 |
| Underlayer | 0 | 224,624 | +224,624 |
| Outer wardrobe | 269,531 | 424,694 | +155,163 |
| Staff and spell | 13,879 | 60,433 | +46,554 |
| **Total** | **589,872** | **1,069,872** | **+480,000** |

Clothing accounts for **379,787** of the added polygons under this grouping. The design also changed how parts were divided. V4 includes its graphite base and seams with the body. V6 isolates a fitted suit and keeps an earlier hidden 2,816-polygon portrait collar in the underlayer inventory. Some accessories moved into the hair collection. Comparing group totals requires that context.

## How to read and reproduce the numbers

- **Scope.** The [inventory](v6-mesh.csv) covers V4 and 35 V6 saves, including 24 numbered checkpoints, nine studio or volume studies and two setup scenes. Each row describes a snapshot. Adding rows would count the same geometry repeatedly.
- **Counting.** Blender reads each character mesh object once, including hidden production parts. Vertices and polygons come from mesh data before modifiers. Curves have their own column. The inventory excludes the studio, reference guides, facial control drawings and background particles. It includes the staff and the hand spell. The material column counts distinct materials assigned to the included meshes and curves. Evaluated triangle counts will differ after modifiers and tessellation.
- **Rig scope.** V4 uses a single 74-bone rig. The V6 facial armature has 870 bones, with another 171 in its control board. Both are separate from the 59-bone textile armature at C19–C22 and the 93-bone body and clothing armature at C23–C24. The 93 includes 30 finger bones.
- **Geometry check.** The script hashes polygon sizes and ordered vertex indices, then hashes the local vertex coordinates separately. For successive numbered checkpoints with identical loop hashes it computes Euclidean distances in local coordinates, using 1 Blender unit = 1 metre. No expression, armature or modifier is baked into those distances.
- **Pictures.** The wireframes are orthographic Blender Workbench views. Subdivision and bevel were suppressed, deformers and shell thickness retained, and polygon edges drawn over clay. The head panels use the eye centres for alignment. The heat maps use the later base surface for each pair and an interpolated colour per vertex. Studio lighting adds shading to the map colours.

To rerun the count with your own local scene files, point the [Blender script](../tools/v6/mesh/measure.py) at a directory containing `V4/` and `V6/`. It reads only the checkpoints present and writes fresh CSV files to the output directory. Reading the published tables requires no Blender installation.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  -P tools/v6/mesh/measure.py -- /path/to/Astreline /path/to/output
```
