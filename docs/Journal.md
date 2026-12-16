[Astreline](../README.md) / **Conversation and iteration journal** · [Mesh atlas](Mesh.md) · [Blender guide](Blender.md)

# The conversation behind Astreline

This is a development record rather than a showcase of only the final render. The exchanges below preserve the sequence of Kléber's requests, including the decision to restart the figure and the later feedback about the ear. The quotations are English translations of the original French messages. The assistant-side descriptions summarize the actual saved Blender scenes, Python scripts and renders; they are not verbatim recovered assistant replies. The tool preference was part of the prompts. The saved files alone do not establish which plugin was invoked in every run.

[ V1 — initial pose ](#v1) · [ Orbit ](#orbit) · [ V2 — reference sheets and rig ](#v2) · [ V3 — face run ](#v3) · [ V4 — clothes ](#v4) · [ V5 — animation ](#v5)

## V1

### Exchange: create the character from one reference

**Kléber**

> Generate a 3D model from this reference image. Give the glowing elements light effects. Make the 3D model as close as possible to the reference.

The request was repeated with an explicit preference for **SVG & 3D Design**.

**Kléber — corrective instruction**

> No, please start over with an empty model, without using a face asset.

**Assistant work, reconstructed from the result**

- Build the figure directly in the reference pose, with the braid, long split coat, staff and opening hand.
- Construct the head and its facial components instead of bringing in a reusable face.
- Add emissive crystals and light effects on the staff, jewelry and palm.
- Render several angles to expose the silhouette.

[![Original V1 turnaround.](images/turnaround-v1.jpg)](../Projets/Astreline/V1/Rendus/Astreline-Trois-Vues.png)

| Original face and costume | Actual geometry |
| --- | --- |
| [Full portrait](../Projets/Astreline/V1/Rendus/Astreline.png) | [V1 in the full mesh atlas](Mesh.md#full-character) |
| The first saved figure is posed and dressed. | The face is assembled from a dense main surface and separate eye, eyelid, nose, lip and ear details. The rig count is zero. |

**Result and next decision.** The first version established the visual identity and the costume. Its fixed pose made the silhouette and luminous effects testable but prevented a normal character-rig animation. Only the saved V1 result survives for the initial prompts and correction; an earlier rejected face-asset result is not available for comparison. The first clothed illustration and later dressed turnaround appeared in the conversation. The three surviving construction reference sheets are included below.

[Open the V1 scene](../Projets/Astreline/V1/Astreline.blend) · [Construction script](../Projets/Astreline/V1/forge.py)

## Orbit

### Exchange: make the static model move visually

**Kléber**

> Could you make a short video with the camera moving around the character and animate the light effects on the staff and the hand?

**Assistant work, reconstructed from the result**

Retain V1's body pose; make the camera travel around the figure, animate the crystal intensity and palm filaments. The loop goes through the front, profiles and back.

[![Orbit frames 1, 49, 92 and 151.](images/orbit.jpg)](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/Travelling/Rendus/Astreline-Travelling.mp4)

[![Eight-second orbit.](images/orbit.gif)](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/Travelling/Rendus/Astreline-Travelling.mp4)

**Result and next decision.** The 192-frame, eight-second orbit demonstrates the appearance of the original figure from all angles. The character remains fixed; the next request changed the target to a more detailed, rigged asset.

[Orbit scene](../Projets/Astreline/Travelling/Astreline-Travelling.blend) · [Camera and light curves](../Projets/Astreline/Travelling/orbit.py)

## V2

### Exchange: improve the model and make it reusable

**Kléber**

> What would you need to make this a more detailed, rigged character asset?

A clothed T-pose turnaround showing the front, side and back was provided in the conversation. The preparation then moved to three separate construction reference sheets.

**Kléber**

> I put the three sheets in the Astreline folder. Maybe start with just the character. We can come back to the clothes later.

> If it would give a better result, feel free to start completely from scratch.

### The references introduced between V1 and V2

The sheets are the actual project inputs preserved in the folder, with front, side and rear views. They supplied a more usable modeling target than a single dramatic pose.

**Body and proportions**

[![Body construction sheet: front, side and rear.](../Projets/Astreline/References/Corps.png)](../Projets/Astreline/References/Corps.png)

**Bare head and facial proportions**

[![Bare head construction sheet: front, side and rear.](../Projets/Astreline/References/Visage.png)](../Projets/Astreline/References/Visage.png)

**Hair shape, braid and rear volume**

[![Hair reference sheet: three angles.](../Projets/Astreline/References/Coiffure.png)](../Projets/Astreline/References/Coiffure.png)

**Assistant work, reconstructed from the result**

- Rebuild the figure in T-pose with a close-fitting graphite underlayer, leaving the full costume for later.
- Add a 74-bone armature, FK/IK controls, fingers, gaze target and seven braid bones.
- Check articulation using a short gesture test: blink at frame 19, bend elbows and change finger poses at frames 32 and 44.

[![V2 rigged T-pose front, profile and rear.](images/turnaround-v2.jpg)](../Projets/Astreline/V2/Rendus/Astreline-V2-Trois-Vues.png)

[![V2 hairstyle study, including the braid, profile and rear.](images/hair.jpg)](../Projets/Astreline/V2/Rendus/Astreline-V2-Coiffure.png)

**Kléber — tool verification**

> Did you use the plugin?

That question is retained because tool choice was part of the collaboration. There is no separate saved visual result attached to this exchange.

**Result and next decision.** V2 made animation possible and established the reusable body and hair. The bare-head check revealed the next issue: the ear looked partly detached. The user narrowed the next run to facial structure only.

[Gesture test](../Projets/Astreline/V2/Rendus/Astreline-V2-Geste.png) · [Bare head](../Projets/Astreline/V2/Rendus/Astreline-V2-Visage.png) · [V2 scene](../Projets/Astreline/V2/Astreline-V2.blend) · [Armature source](../Projets/Astreline/V2/Sources/armature.py)

## V3

### Exchange: a dedicated face-only run

**Kléber**

> Using the current 3D model and SVG & 3D Design, I want you to work exclusively on making the 3D face and head match the reference. I want clean, realistic topology. I can see that the ear is half floating. The facial features do not quite match. I can send the reference images again if needed.

**Assistant work, reconstructed from the artifacts**

The current rigged model and construction sheets became the starting point. The assistant restricted the revision to the head and facial details, treating the ear attachment as a concrete geometry problem. Hair was hidden during the study and restored for a final appearance check. The body and braid mesh counts remained unchanged.

### 1. Diagnose and repair the ears

[![The original saved sequence: floating ear before the run, integrated ear, refined ear and final topology.](images/iterations/v3-ear-run.jpg)](images/iterations/v3-ear-run.jpg)

The original study files span the first ear close-up at 19:39 to the final mesh close-up at 20:09 on December 16, 2026 (local file timestamps). In the V2 side view the ear consists of separate attached-looking pieces. The V3 run integrates the outside rim, inner folds and lobe into the main head surface. The checks look at front, profile, oblique and rear angles.

### 2. Bring the face closer to the reference

[![Original face, lip study, proportional refinement and final face.](images/iterations/v3-face-run.jpg)](images/iterations/v3-face-run.jpg)

The intermediate renders show the progression from the initial face to lip volume, face proportions, brow and eye refinements. The retained files are named within the contact sheet so the sequence can be inspected without claiming a separate public version for each test.

[![Bare-head target, V2 and V3 front/profile.](images/faces.jpg)](images/faces.jpg)

The reference comparison shows changes in eyelids, lips and chin. Lighting and camera framing vary across the original studies, and some stylization and differences around the eyebrows and inner ear remain.

### 3. Check facial topology and expressions

[![Final V3 head cage and facial edge loops.](images/topology.jpg)](../Projets/Astreline/V3/Rendus/Astreline-V3-Topologie.png)

| Main head mesh, before subdivision | V1 | V2 | V3–V5 |
| --- | ---: | ---: | ---: |
| Polygons | 83,232 | 31,906 | 18,564 |
| Quads | 83,232 | 31,490 | 18,564 |
| Triangles | 0 | 416 | 0 |
| Ear | Separate pieces | Separate pieces | Integrated in the head |

The V3 head has 18,730 vertices and 18,564 quads in one connected surface. Four openings remain at the base of the neck, inside the mouth and beneath the two eyelids. Eyes, teeth, lashes and brows are separate. Ten expression shape keys sit alongside the rest shape. The reduction in main head polygon count is 41.8% from V2; this is a topology observation, not a likeness score.

[![Blink test, eye details, hair-on validation and final hair-on portrait.](images/iterations/v3-eye-hair-run.jpg)](images/iterations/v3-eye-hair-run.jpg)

[![Final expression checks: rest, blink and smile.](images/expressions.jpg)](../Projets/Astreline/V3/Rendus/Astreline-V3-Expressions.png)

[![The face and hairstyle in V1, V2, V3, V4 and V5.](images/iterations/portraits.jpg)](images/iterations/portraits.jpg)

**Result and next decision.** The refined face was retained and the user explicitly approved moving on to the wardrobe. V4 and V5 carry forward exactly the same main head polygon count and all-quad layout.

[Reference and final head in three views](../Projets/Astreline/V3/Rendus/Astreline-V3-Comparatif.png) · [Final hair-on head](../Projets/Astreline/V3/Rendus/Astreline-V3-Visage.png) · [V3 scene](../Projets/Astreline/V3/Astreline-V3.blend) · [Ear construction script](../Projets/Astreline/V3/Sources/oreilles.py)

## V4

### Exchange: dress the improved character

**Kléber**

> That's better. Add the clothes and make a render.

**Assistant work, reconstructed from the result**

The V1 design returns on the V3 rig: layered coat and cape, high collar, metallic ornament, gloves, boots, crossed belts, pouch, lantern and staff. The garment mesh is fitted to the character, retaining the V3 face and hair. The underlayer is cropped beneath the boots in the dressed scenes to keep it from showing through.

| Original costume (V1) | Fitted V4 costume |
| :---: | :---: |
| [![V1 turnaround](images/turnaround-v1.jpg)](../Projets/Astreline/V1/Rendus/Astreline-Trois-Vues.png) | [![V4 turnaround](images/turnaround-v4.jpg)](../Projets/Astreline/V4/Rendus/Astreline-V4-Trois-Vues.png) |

[![Costume geometry parallel across all five versions.](images/iterations/costume-wire.jpg)](images/iterations/costume-wire.jpg)

[![V1, V4 and V5 silhouette with the original and fitted wardrobe.](images/silhouettes.jpg)](images/silhouettes.jpg)

**Result and next decision.** A posed presentation scene and reusable costumed T-pose asset were completed. The user requested an animation using the rig rather than another turntable.

[4K V4 portrait](../Projets/Astreline/V4/Rendus/Astreline-V4-4K.png) · [V4 presentation scene](../Projets/Astreline/V4/Astreline-V4.blend) · [Reusable dressed asset](../assets/Modeles/Personnages/Astreline/Revisions/V4/Astreline-V4-Asset.blend)

## V5

### Exchange: animate the staff and hands

**Kléber**

> Since the model is rigged, could you make a small animation? Not necessarily walking, just have her move her staff and her hands.

> Take your time, two to three seconds per shot.

**Assistant work, reconstructed from the result**

The rig drives the staff lift and hand gestures. A 144-frame sequence at 24 fps uses two shots of 72 frames each, preserving the requested three seconds per shot.

| Shot | Time | Action |
| --- | --- | --- |
| A · Call | 0–3 s | Whole character raises the staff, then brings it down; the crystal intensifies. |
| B · Awakening | 3–6 s | A closer camera observes the open left hand, gaze and rising crystal. |

[![The two-shot sequence in still frames.](images/shots.jpg)](images/shots.jpg)

| Final materials and luminous effects | The same animation with mesh edges |
| :---: | :---: |
| [![Rendered invocation.](images/invocation.gif)](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4) | [![Wireframe animation preview.](images/iterations/invocation-wire.gif)](images/iterations/invocation-wire.gif) |

Both GIFs are lightweight six-second loop previews of the same animated scene.

[![Hand geometry and poses across V1–V5.](images/iterations/hands-wire.jpg)](images/iterations/hands-wire.jpg)

[![Staff construction across V1–V5.](images/iterations/staff-wire.jpg)](images/iterations/staff-wire.jpg)

**Result.** The final character has the revised face, the rigged base, the fitted wardrobe and a six-second animated performance. The sequence is a rig and presentation test, rather than a verified production retopology or general-purpose motion library.

[Final 4K animation](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4) · [V5 Blender scene](../Projets/Astreline/V5/Astreline-V5.blend) · [Standalone action](../assets/Animations/Personnages/Astreline/Astreline-Invocation-Action.blend)

---

[Continue to the component-by-component mesh atlas →](Mesh.md)


