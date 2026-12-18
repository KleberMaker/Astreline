[Astreline](../README.md) / **Mesh atlas** · [Conversation journal](Journal.md) · [Blender guide](Blender.md)

**New comparison** · [V4 versus V6 and the 24 V6 checkpoints](V6-Mesh.md) · [Interactive before and after](V6.md#try-the-before-and-after-slider)

# Mesh comparison atlas — V1 to V5

Each strip reads left to right from the first fixed-pose character to the animated version. Select an image to open its full-resolution contact sheet and zoom in on the actual polygon edges.

## Full character

[![All five character meshes from the front.](images/iterations/body-wire.jpg)](images/iterations/body-wire.jpg)

V1 is the original posed, dressed character. V2 and V3 are the T-pose rigged base. V4 restores the costume and V5 shows the animated asset at frame 119. The different silhouettes represent the project history, including its deliberate changes of scope.

### Rigged underlayer

[![Isolated rigged base from V2 through V5.](images/iterations/base-wire.jpg)](images/iterations/base-wire.jpg)

There is no equivalent independent rigged underlayer in V1. V2 and V3 have a full graphite base, separate hands and feet; V4 and V5 retain the hidden cropped body beneath clothes and boots. Feet hidden by the boots are deliberately excluded from the dressed underlayer views. The body mesh retains 10,740 polygons in V2–V5.

## Head and face

### With the hair, original materials

[![Matched hair-on portraits for all five versions.](images/iterations/portraits.jpg)](images/iterations/portraits.jpg)

These comparison portraits are new renders of the existing scenes. They include the hairstyle in every version, including V3, whose original file opens with the hair hidden for inspection. The V1 and V5 faces are slightly turned, reflecting their pose.

### With the hair, geometry exposed

[![Neutral character meshes with hair visible.](images/iterations/hair-on-wire.jpg)](images/iterations/hair-on-wire.jpg)

### Bare face and ears

[![Front facial polygon cages.](images/iterations/face-wire.jpg)](images/iterations/face-wire.jpg)

[![Profile facial polygon cages.](images/iterations/profile-wire.jpg)](images/iterations/profile-wire.jpg)

The V1 face has dense geometry and separately constructed details. V2 introduces a new head and rig, but the ear attachment remains a problem. V3 creates one connected head surface with integrated ear loops. V4 and V5 preserve the V3 structure. For the actual sequence of saved repair tests see the [face-only session in the journal](Journal.md#v3).

### Ear repair in detail

[![Before, ear repair and final ear topology.](images/iterations/v3-ear-run.jpg)](images/iterations/v3-ear-run.jpg)

[![V3 head topology including ear close-up.](images/topology.jpg)](../Projets/Astreline/V3/Rendus/Astreline-V3-Topologie.png)

## Hair

[![Isolated hairstyle mesh and curves.](images/iterations/hair-wire.jpg)](images/iterations/hair-wire.jpg)

The first version uses its own collection of locks, braid and curves. V2 introduces the rigged hairstyle. V3 retains the hair mesh counts while working on the face. The same mesh inventory continues into the dressed and animated versions, where the pose changes the braid position.

## Hands

[![Open hand, T-pose fingers, V4 posed hand and V5 animated hand.](images/iterations/hands-wire.jpg)](images/iterations/hands-wire.jpg)

V1 constructs the hand directly in the reference gesture. V2 introduces individually controlled fingers and the same underlying hand mesh group is retained through V5. These crops isolate the hand geometry from the surrounding costume and effects.

## Costume and staff

[![Clothing and accessories isolated.](images/iterations/costume-wire.jpg)](images/iterations/costume-wire.jpg)

[![Staff head, metal framework and crystal.](images/iterations/staff-wire.jpg)](images/iterations/staff-wire.jpg)

Both elements exist in V1, are deferred during the body/face-only V2 and V3 stages, then return in V4. The V5 staff and hands are animated. Missing cells mark deliberate scope decisions in the user's prompts.

## Animation with the mesh exposed

[![V5 animation rendered as a wireframe on neutral clay.](images/iterations/invocation-wire.gif)](images/iterations/invocation-wire.gif)

Six-second lightweight GIF preview, 12 sampled frames per second, matching the original two camera shots. The camera, rig animation and geometric spell movement are preserved; the original materials and emission are disabled.

## Measured geometry

The inventory reads the five actual saved scenes in Blender, rather than estimating mesh counts from rendered images. V1–V4 are sampled at frame 1 and V5 at frame 119.

[![Stacked bar graph of character base mesh polygon counts.](images/iterations/geometry-budget.jpg)](images/iterations/geometry-budget.jpg)

| Character collection (base mesh polygons) | V1 | V2 | V3 | V4 | V5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Head, eyes and mouth | 103,976 | 89,284 | 82,064 | 82,064 | 82,064 |
| Hair | 74,204 | 171,108 | 171,108 | 171,108 | 171,108 |
| Body, hands and seams | 15,076 | 53,290 | 53,290 | 53,290 | 53,290 |
| Clothing and accessories | 176,269 | — | — | 269,531 | 269,531 |
| Staff and magic | 14,404 | — | — | 13,879 | 14,095 |
| **Total mesh polygons** | **383,929** | **313,682** | **306,462** | **589,872** | **590,088** |
| Mesh objects | 525 | 287 | 223 | 1,045 | 1,072 |
| Curve objects | 949 | 4 | 4 | 115 | 117 |
| Rig bones | 0 | 74 | 74 | 74 | 74 |

The V1 body is built largely through its clothes, so only its hand meshes fall in the body category. The head group contains all head-related meshes, unlike the main-surface measurements below. Curve objects in ornament, braid and magical effects are counted separately from polygon totals. All figures include objects present in the character collection, even when hidden for the final presentation. They sum base mesh polygons per object, excluding generated subdivision, bevel, instancing and curve tessellation. They are neither evaluated triangle counts nor an assessment of final real-time performance.

[Download the measured CSV](mesh-inventory.csv).

### Main head surface

[![Main head polygon counts, showing the reduction between V2 and V3.](images/iterations/head-topology-budget.jpg)](images/iterations/head-topology-budget.jpg)

| Main head surface only | V1 | V2 | V3 | V4 | V5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Quads | 83,232 | 31,490 | 18,564 | 18,564 | 18,564 |
| Triangles | 0 | 416 | 0 | 0 | 0 |
| Ear integration | Separate | Separate | Integrated | Integrated | Integrated |
| Connected main head (V3 structure) | — | — | Yes | Yes | Yes |

V3 reduces the main head polygon count by 41.8% compared with V2 and eliminates triangles from that surface. The original issue was the ear connection, so the structural change matters more than the numerical reduction alone. Separate eye geometry and details remain outside this head-only count.

## How the atlas was rendered

- Actual saved `.blend` files were opened read-only for the comparisons; the original scenes were retained unchanged.
- For neutral views, Blender Workbench uses a common gray studio material, with a thin edge overlay generated from the existing polygons. Subdivision and bevel modifiers are disabled in these comparison renders to reveal the authored cage; armature deformation and cloth shell thickness are retained.
- Hair and costume curves are represented as solid neutral geometry. They do not have polygon edges until converted or evaluated, so curved parts may appear smooth.
- Isolation views hide unrelated components, while retaining the source poses and mesh relationships. Some very dense decorative meshes are hard to read at GitHub's inline image size; open the full-size figure to enlarge it.
- This is a geometric and visual comparison, not a verified deformation, manifold, UV or production-performance audit. The original reference matching and realism remain subjective.

[Return to the iteration journal](Journal.md) · [Open the Blender scenes and rig guide](Blender.md)
