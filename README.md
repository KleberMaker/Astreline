# Astreline · Six versions of a Blender character

[![Astreline V6 holding the staff and casting a spell above her palm. Open the full 3840 × 2160 still.](docs/images/v6/invocation.jpg)](Projets/Astreline/V6/Rendus/Astreline-V6-C24-Invocation-Cowboy-4K.png)

**[Download the before/after slider · FR / EN](https://github.com/KleberMaker/Astreline/raw/refs/heads/main/docs/Astreline-Compare.html?download=1)** · [1080p film](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V6/Rendus/Astreline-V6-C24-Invocation-1080p.mp4) · [4K still](Projets/Astreline/V6/Rendus/Astreline-V6-C24-Invocation-Cowboy-4K.png) · [Blender study](docs/V6.md#open-the-blender-study)

Kléber's most useful correction was surprisingly small. The chin was already in the right place. The jaw was already wide enough. A short hollow just behind the chin made the profile look wrong. Correcting it moved only **5.1%** of the head vertices by more than 0.01 mm.

This project documents how those reviews shaped Astreline. V4 established the dressed character, V5 put her in motion, and V6 started over from the references with a MetaHuman face. V6 has **24 saved checkpoints**. Each has a visual record, a decision and a modeled API budget.

## Compare V4 and V6

[![Animated preview of the V4 to C24 portrait comparison. Click to download the interactive viewer.](docs/images/v6/slider.gif)](https://github.com/KleberMaker/Astreline/raw/refs/heads/main/docs/Astreline-Compare.html?download=1)

Open **[Astreline-Compare.html](docs/Astreline-Compare.html)** with GitHub’s **Download raw file** button, then open the saved file in a browser. The 15 comparisons work offline. Drag the divider or use the arrow keys. Double-click a detail to zoom. The portraits are aligned on the eyes. Pose, camera and light still differ.

| Start here | What you can inspect |
| --- | --- |
| [All 24 checkpoints](docs/V6.md) | Each review from the first head to the animated staff, with one render per step |
| [Mesh atlas](docs/V6-Mesh.md) | Wireframes, heat maps, 36 scene inventories and 23 consecutive comparisons |
| [Skin and cloth](docs/V6-Details.md) | Eye reflections, lip corners, damask, metal thread, buckles and glove stitching |
| [Animation](docs/V6-Motion.md) | Synchronized playback, expression tests, the sleeve repair and the timing of the spell |
| [API cost scenarios](docs/V6-Costs.md) | Low, central and high estimates by checkpoint, assumptions, CSVs and calculation code |
| [V1–V5 journal](docs/Journal.md) | The original requests and the first five builds |

## Where did 480,000 more polygons go?

[![The V4 and V6 character cages, from the fitted base to the dressed figure.](docs/images/v6/mesh/bodies.jpg)](docs/V6-Mesh.md)

The character inventory grew from **589,872** base polygons in V4 to **1,069,872** in C24. Clothing accounts for 379,787 of the increase under the [published grouping](docs/V6-Mesh.md). The head itself went from 18,564 to 24,002 quads. Inside V6, every head retained the same polygon connections.

[![Four maps of the base head show the extent of the cheek, broad volume, jaw and lip edits.](docs/images/v6/mesh/changes.jpg)](docs/V6-Mesh.md#how-broad-was-each-edit)

The broad C07 correction affected 23,669 vertices. The C09 jaw correction affected 1,218. The colour scale resets for each image. Use the [measured distances](docs/v6-mesh-displacement.csv) to compare magnitudes.

## When the polygon count stayed still

[![Shoulder construction and close-up comparison of the cape's trim and embroidery.](docs/images/v6/detail/cloth.jpg)](docs/V6-Details.md#cloth)

C20 and C21 both have **997,017 polygons and 45 assigned materials**. Follow the gold line on the cape in the close-ups. The textile pass gave the thread fine ridges and the violet cloth a woven motif. That pass represents **€0.68** in the central API simulation.

## One gesture, two ways to film it

[![V5 on the left cuts at three seconds. V6 on the right follows the entire gesture in one continuous shot.](docs/images/v6/motion/invocation.gif)](docs/V6-Motion.md)

The preview compares the first 5.5 seconds at equal elapsed time. V5 moves closer for the palm reveal. V6 keeps the feet, staff and hem in view. [Compare the two films at 24 fps](docs/V6-Motion.md) or [inspect the rig in Blender](docs/V6.md#open-the-blender-study).

## What the iterations might cost

[![Estimated API costs for both production paths.](docs/images/v6/cost/api-comparison.svg)](docs/V6-Costs.md)

| Comparable task | Earlier run | V6 |
| --- | ---: | ---: |
| Clothing and trim | V4 · €2.30 | C18–22 · €9.98 |
| Rig and performance | V5 · €1.75 | C23–24 · €3.10 |
| Production path | V1–5 including orbit · €15.86 | C01–24 · €35.86 |

**These are modeled API costs. Actual spend is unknown.** V4 worked on an existing rig, whereas V6 rebuilt the character. The V6 estimate including the two export requests is **€36.43**, ranging from €19.80 to €105.48 across assumptions. This excludes local rendering, human time and publication. [See the method and the effect of reused code](docs/V6-Costs.md).

---

## The original builds · V1–V5

The first five versions remain available with their reference sheets, intermediate studies, native Blender scenes and two-shot animation.

[Conversation journal](docs/Journal.md) · [Experimental record](docs/Journal.md#experimental-record) · [Earlier mesh atlas](docs/Mesh.md) · [Earlier cost ledger](docs/Costs.md) · [Original Blender guide](docs/Blender.md)

## 1. Compare V1 through V5

[![Hair-on portraits from V1 through V5, rendered again from each saved Blender scene.](docs/images/iterations/portraits.jpg)](docs/images/iterations/portraits.jpg)

[![The full character with visible polygon edges in each of the five versions.](docs/images/iterations/body-wire.jpg)](docs/images/iterations/body-wire.jpg)

The portraits use the original scene materials and broadly matched close-up framing. The neutral wire views show the actual authored meshes with automatic subdivision and bevel disabled. V1 is a fixed figure, V2–V3 are shown in T-pose, V4 is dressed, and V5 is shown at animation frame 119. Camera angles and poses therefore differ slightly.

| Version | Kléber's feedback / request (English translation) | What changed | Saved scene |
| --- | --- | --- | --- |
| [V1 · Initial model](docs/Journal.md#v1) | “Start over with an empty model, without using a face asset.” | A directly constructed posed figure, original hair, costume, staff and glowing crystals. | [V1](Projets/Astreline/V1/Astreline.blend) |
| [Orbit](docs/Journal.md#orbit) | “Move the camera around the character and animate the light effects.” | A full camera turn around V1; moving spell and light intensity. | [Orbit](Projets/Astreline/Travelling/Astreline-Travelling.blend) |
| [V2 · Rigged base](docs/Journal.md#v2) | “Start with just the character. We can come back to the clothes later.” | Three construction sheets; new T-pose body and 74-bone rig. | [V2](Projets/Astreline/V2/Astreline-V2.blend) |
| [V3 · Dedicated face run](docs/Journal.md#v3) | “Focus exclusively on the face and head. The ear looks like it is half floating.” | Integrated ear topology, adjusted facial features and expression checks. | [V3](Projets/Astreline/V3/Astreline-V3.blend) |
| [V4 · Costume](docs/Journal.md#v4) | “That's better. Add the clothes and make a render.” | A fitted costume and staff on the V3 rig, retaining the revised face. | [V4](Projets/Astreline/V4/Astreline-V4.blend) |
| [V5 · Animation](docs/Journal.md#v5) | “She moves her staff and hands… take your time, 2–3 seconds per shot.” | Six seconds of character animation, two cameras and an animated crystal spell. | [V5](Projets/Astreline/V5/Astreline-V5.blend) |

### Earlier API estimates by stage

[![Estimated token use and API equivalent for five versions and the orbit](docs/images/iterations/api-budget.svg)](docs/Costs.md)

The central GPT-6.3 Astra simulation gives **2.55 million tokens and €15.86** for production, including the orbit. Additional GIFs, follow-up questions and publication work bring the total to **€20.84**. These are hypothetical reproduction costs. The original sessions have no recoverable billing records.

[Compare each request and the low, central and high scenarios](docs/Costs.md#by-request) · [Download the CSV](docs/api-budget.csv)

## 2. The feedback loop

```mermaid
flowchart TD
    V1["V1 · Match the concept in a fixed pose"] --> O["Orbit · Evaluate the silhouette and magic"]
    O --> F["New feedback · More detail and a rig"]
    F --> R["Three construction sheets · Body, head, hair"]
    R --> V2["V2 · Rebuild the rigged base"]
    V2 --> E["Feedback · Floating ear and facial mismatch"]
    E --> V3["V3 · Dedicated face-only run"]
    V3 --> C["Approval · Add the costume"]
    C --> V4["V4 · Fit clothes and staff"]
    V4 --> A["Request · Animate the staff and hands"]
    A --> V5["V5 · Two shots, three seconds each"]
```

### From V1 to V2 — build better references before building the rig

The initial fixed-pose scene established the design. When the request shifted to a detailed reusable character, three orthographic construction sheets were added to the project folder. They separated anatomical proportions, the bare face and the hairstyle so that each could be checked independently.

[![The construction sheets for the body, bare face and hair.](docs/images/iterations/reference-sheets.jpg)](docs/Journal.md#v2)

Original references: [body](Projets/Astreline/References/Corps.png) · [bare head](Projets/Astreline/References/Visage.png) · [hair](Projets/Astreline/References/Coiffure.png).

### From V2 to V3 — one targeted face run

Kléber identified a partly detached ear and facial features that were still too far from the reference. The next session concentrated on the head while retaining the body, hair and rig.

[![Original ear studies from the dedicated V3 run, from the initial gap through the final wireframe.](docs/images/iterations/v3-ear-run.jpg)](docs/Journal.md#v3)

[![Hair removed, showing the five versions' facial topology.](docs/images/iterations/face-wire.jpg)](docs/images/iterations/face-wire.jpg)

[![Facial feature refinements and final head from the dedicated run.](docs/images/iterations/v3-face-run.jpg)](docs/Journal.md#v3)

[![The head surface polygon counts by version.](docs/images/iterations/head-topology-budget.jpg)](docs/Mesh.md#measured-geometry)

The main V2 head surface had 31,906 polygons. V3 reduced it to 18,564 quads, integrated both ears and kept expression controls. V4 and V5 retain that surface. These figures describe geometry structure; resemblance is assessed through the reference and render comparisons.

### From V3 to V4 — return to the original costume

[![Five costume states with geometry exposed. V2 and V3 intentionally defer the costume.](docs/images/iterations/costume-wire.jpg)](docs/images/iterations/costume-wire.jpg)

[Compare original and fitted costume turnarounds](docs/Journal.md#v4). The V4 wardrobe follows the original design while being fitted to the rigged V3 character.

### From V4 to V5 — put the rig in motion

| First motion test: V1 orbit | Final animation: V5 invocation |
| :---: | :---: |
| [![V1 camera travelling and glowing effects.](docs/images/orbit.gif)](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/Travelling/Rendus/Astreline-Travelling.mp4) | [![V5 staff and hand animation.](docs/images/invocation.gif)](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4) |
| 8 seconds, camera and light effects | 6 seconds, character rig and spell effects |
| [4K MP4](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/Travelling/Rendus/Astreline-Travelling.mp4) | [4K MP4](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4) |

See the [same V5 animation in wireframe](docs/Mesh.md#animation-with-the-mesh-exposed). Both videos are silent, vertical 2160 × 3840 renders at 24 fps. The GIFs are lightweight previews.

## 3. Geometry breakdown

[![Geometry budget grouped by body, face, hair, clothing and staff.](docs/images/iterations/geometry-budget.jpg)](docs/Mesh.md#measured-geometry)

| Study | V1–V5 comparison |
| --- | --- |
| Full body and underlayer | [Polygon cage](docs/images/iterations/body-wire.jpg) · [Rigged base](docs/images/iterations/base-wire.jpg) |
| Head and face | [Front](docs/images/iterations/face-wire.jpg) · [Profile](docs/images/iterations/profile-wire.jpg) · [Hair on](docs/images/iterations/hair-on-wire.jpg) |
| Hairstyle | [Isolated hair](docs/images/iterations/hair-wire.jpg) |
| Hands | [Hand topology and poses](docs/images/iterations/hands-wire.jpg) |
| Costume and props | [Clothing](docs/images/iterations/costume-wire.jpg) · [Staff and crystal](docs/images/iterations/staff-wire.jpg) |

[Open the illustrated mesh comparison atlas](docs/Mesh.md) for all these views on one page, mesh counts, interpretation and limitations. All figures represent the real saved models, not generated concept pictures.

## 4. The V1–V5 development journal

- [Conversation and evidence, V1–V5](docs/Journal.md): English translations of the user prompts, the response evidenced by files, intermediate renders and what prompted the next revision.
- [Experimental record](docs/Journal.md#experimental-record): hypotheses, controlled variables, observed results, geometry measurements, artifact time windows and tool provenance. [Future test protocol](docs/Journal.md#protocol-for-future-iterations).
- [Mesh atlas and measurements](docs/Mesh.md): equivalent component views and a [CSV inventory](docs/mesh-inventory.csv).
- [Blender guide](docs/Blender.md): rig, expressions, actions and source scripts.

## 5. Work with the V4 and V5 assets

[![A still from the second shot of the final V5 animation.](docs/images/cover.jpg)](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4)

- [Animated V5 scene](Projets/Astreline/V5/Astreline-V5.blend) — open in Blender 5.3 and play. The camera changes at frame 73.
- [Reusable dressed V4 asset in T-pose](assets/Modeles/Personnages/Astreline/Revisions/V4/Astreline-V4-Asset.blend).
- [Standalone invocation action](assets/Animations/Personnages/Astreline/Astreline-Invocation-Action.blend).

No add-on is required for playback. The original filenames, rig identifiers and embedded production notes retain their French names. The journal translates the original French prompts; descriptions of the assistant's work are reconstructed from the preserved scenes, scripts and renders rather than presented as verbatim assistant messages.
