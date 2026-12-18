[Astreline](../README.md) / **Conversation and iteration journal** · [Mesh atlas](Mesh.md) · [Blender guide](Blender.md)

**18 December 2026** · [V6 experiment record](#v6) · [Checkpoints C01–C24](V6.md) · [Before and after](V6.md#try-the-before-and-after-slider)

# The conversation behind Astreline

This is a development record rather than a showcase of only the final render. The exchanges below preserve the sequence of Kléber's requests, including the decision to restart the figure and the later feedback about the ear. The quotations are English translations of the original French messages. The assistant-side descriptions summarize the actual saved Blender scenes, Python scripts and renders; they are not verbatim recovered assistant replies. The tool preference was part of the prompts. The saved files alone do not establish which plugin was invoked in every run.

[ V1 — initial pose ](#v1) · [ Orbit ](#orbit) · [ V2 — reference sheets and rig ](#v2) · [ V3 — face run ](#v3) · [ V4 — clothes ](#v4) · [ V5 — animation ](#v5)

## Experimental record

The project is a sequence of human-guided tests, not a controlled benchmark of AI models. Each saved revision changes a specific part of the production process. The hypotheses and acceptance criteria below are reconstructed from the user requests and surviving artifacts; they were not recorded as a pre-registered test protocol.

### Test matrix

| Run | Hypothesis and variable under test | Input / elements retained | Evidence and outcome | Decision |
| --- | --- | --- | --- | --- |
| [V1](#v1) | A new model built from an empty scene can reproduce the reference's silhouette, face, costume and light effects without a pre-existing face asset. | One posed concept; prior face-asset attempt explicitly rejected. | [Turnaround](../Projets/Astreline/V1/Rendus/Astreline-Trois-Vues.png); 383,929 base mesh polygons; no armature. Design established, but the rejected attempt is not preserved. | Test presentation with a camera orbit. A reusable character requires a new base. |
| [Orbit](#orbit) | Camera movement and animated emission can demonstrate the static model from multiple angles without rebuilding it. | V1 character and fixed pose. | [192-frame video](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/Travelling/Rendus/Astreline-Travelling.mp4), 8 s at 24 fps; staff and palm light curves. This is not a character-motion test. | Move to a rigged, more detailed character. |
| [V2](#v2) | Separate orthographic body/head/hair references and a T-pose rig will make the character independently reusable and animatable. | Same design; three new construction sheets; costume intentionally deferred. | [Turnaround](../Projets/Astreline/V2/Rendus/Astreline-V2-Trois-Vues.png), [gesture](../Projets/Astreline/V2/Rendus/Astreline-V2-Geste.png), 74 bones. The face remains imperfect, with a visibly detached-looking ear. | Keep the rigged base; isolate a face-only correction. |
| [V3](#v3) | Concentrating one iteration on the head will resolve ear attachment and improve facial anatomy without changing the body or hairstyle. | V2 rig, body and hair; bare-head reference; hair hidden for inspection. | [Ear sequence](images/iterations/v3-ear-run.jpg), [face sequence](images/iterations/v3-face-run.jpg), [expressions](../Projets/Astreline/V3/Rendus/Astreline-V3-Expressions.png). Main surface becomes 18,564 quads, zero triangles, one connected component and integrated ears. | Human approval to proceed with clothing; likeness still subjective. |
| [V4](#v4) | Fitting the original costume to the improved rig can restore the design without discarding the V3 face. | V3 revised head, 74-bone rig and hairstyle; V1 costume inspiration. | [Clothed turnaround](../Projets/Astreline/V4/Rendus/Astreline-V4-Trois-Vues.png), [4K portrait](../Projets/Astreline/V4/Rendus/Astreline-V4-4K.png), reusable [dressed asset](../assets/Modeles/Personnages/Astreline/Revisions/V4/Astreline-V4-Asset.blend). Head topology is unchanged. | Use the dressed rig in a real character-animation test. |
| [V5](#v5) | The dressed character and controls can support a short staff-and-hand performance in two cinematic shots. | V4 rig, costume, head and hair; staff and magical props. | [Final video](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4), 144 frames, 24 fps, 6 s, 2160 × 3840. [Wire preview](images/iterations/invocation-wire.gif); sampled action reuse check passed. | Finished demonstration; broader movement, collision and deformation tests remain open. |
| [V6](#v6) | Rebuild from the concept and an independent face base. Separate broad corrections from local and material edits. | [24 visual records](V6.md), 24,002 head quads throughout, [mesh measurements](V6-Mesh.md), [animation checks](V6-Motion.md). | The rig works for the filmed action. Test new poses for garment contacts. |

### Recorded geometry and rig changes

| Metric (authored base geometry) | V1 | V2 | V3 | V4 | V5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Total character mesh polygons | 383,929 | 313,682 | 306,462 | 589,872 | 590,088 |
| Main head polygons | 83,232 | 31,906 | 18,564 | 18,564 | 18,564 |
| Main head triangles | 0 | 416 | 0 | 0 | 0 |
| Mesh objects | 525 | 287 | 223 | 1,045 | 1,072 |
| Armature bones | 0 | 74 | 74 | 74 | 74 |
| Hair polygons | 74,204 | 171,108 | 171,108 | 171,108 | 171,108 |
| Body, hands and seams | 15,076 | 53,290 | 53,290 | 53,290 | 53,290 |

Source: [mesh inventory](mesh-inventory.csv), [measured mesh atlas](Mesh.md#measured-geometry) and the [Blender release check](Blender.md#verification). Counts exclude evaluated subdivision, bevels and curve tessellation. V1 is a posed clothed construction; V2 and V3 omit the costume; V4 and V5 include it. Consequently, the total polygon changes are scope changes, not a universal quality or optimization score. The orbit uses V1 and has no separate comparable character inventory.

- **V1 → V2:** a different construction method and geometry scope, not merely a mesh reduction. The main head shrinks and the body/rig becomes a separately reusable asset.
- **V2 → V3:** the clearest targeted comparison. The main head loses 13,342 polygons (41.8%), the 416 triangles are eliminated, and the head-related mesh group drops by 7,220 polygons. The hair, body group and bone counts stay the same. The release checker also measured 31,901 → 18,730 main-head vertices, six → four boundary groups and 414 → 336 boundary edges. Four openings remain at the neck, mouth and eyelids.
- **V3 → V4:** the costume and accessories return; the scene adds 283,410 base mesh polygons. This is expected for the expanded scope. The body group, hair and main-head counts remain unchanged.
- **V4 → V5:** the geometry count is largely retained (+216 base polygons, all in the staff/magic group); motion, cameras and effects are the main variables. V5 was sampled at frame 119, other revisions at frame 1. The reusable V4 action check compared 11 bones at 13 sample frames, with a maximum measured position difference of 0.00013 mm relative to the V5 scene. That checks sampled motion equivalence, not deformation quality or collision-free playback.

![Main head polygon counts by version](images/iterations/head-topology-budget.jpg)

### Observed production windows

All time values below are local file modification timestamps from the original production folder on **16 December 2026**, measured from the earliest retained artifact in each run to the designated final render. They are approximate artifact windows, not session logs, AI inference time, active human time or render-only durations. Files could have been overwritten, copied or produced outside these windows. Later publication work and GIF conversions are excluded.

| Run | Earliest retained artifact | Final render timestamp | Observed span |
| --- | --- | --- | ---: |
| V1 | 16:59:03 — `read.py` | 17:26:41 — portrait / turnaround | 27 min 38 s |
| Orbit | 17:28:14 — `perf.py` | 17:40:10 — travelling MP4 | 11 min 56 s |
| V2 | 18:04:23 — `cran0.png` | 18:29:31 — four final studies | 25 min 08 s |
| V3 | 19:39:00 — `avant.png` | 20:11:19 — four final studies | 32 min 19 s |
| V4 | 20:21:39 — `outils.py` | 20:39:55 — portrait / turnaround | 18 min 16 s |
| V5 | 20:53:43 — `start.py` | 21:17:14 — 4K invocation MP4 | 23 min 31 s |

These intervals sum to about 2 h 19 min across the six artifact windows. The gaps between runs, reference generation, prior rejected attempts and post-production are not included. No claim is made about cost or efficiency.

### Estimated token use and API equivalent

[![Production budget by version](images/iterations/api-budget.svg)](Costs.md)

The [request-by-request budget](Costs.md#by-request) models a replay using GPT-6.3 Astra. It separates production from later GIFs, replies and publication. The central production scenario totals **2.55 million tokens and €15.86**. The sensitivity scenarios span **€8.82–€45.03**. Historical usage remains unknown. The [calculation assumptions](Costs.md#evidence-and-assumptions) and [CSV](api-budget.csv) make the allocations auditable.

### Tools, model identity and limitations

| Run | Tool instruction in the recovered prompts | Workflow evidenced by the files | AI model / effort / tokens |
| --- | --- | --- | --- |
| V1 | SVG & 3D Design requested; empty-scene restart required. | Blender Python geometry and render scripts. | Not recorded |
| Orbit | Animate camera and light effects. | Blender camera and emission curves; video assembly. | Not recorded |
| V2 | User asked whether the plugin was used. | New construction sheets, Blender body/face/hair, rig and gesture scripts. | Not recorded |
| V3 | SVG & 3D Design expressly requested for head-only work. | Blender Python topology repair, iterative renders and expression controls. | Not recorded |
| V4 | Dress the revised model and render it. | Blender garment fitting, rig and studio scripts. | Not recorded |
| V5 | Animate staff and hands; 2–3 seconds per shot. | Blender motion, camera, light, spell, render and encoding scripts. | Not recorded |

The saved artifacts were verified in Blender 5.3.0. The plugin requests are **not proof** of plugin invocation, and no reliable per-run model identity, reasoning setting, token counts, API pricing or cost logs were recovered. No numeric likeness score or blind human evaluation was recorded. Do not infer these values from file size, timestamp windows or polygon counts.

The human feedback did drive the scope of each run: the original face-asset approach was rejected, the ear defect was highlighted, and V3 was explicitly accepted as sufficient to proceed to clothing. Progression to the next task is documented separately from independent technical acceptance.

## V1

[Estimated production budget](Costs.md#by-request) · 579,518 tokens · €3.99 at the central API rate assumptions.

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

[Estimated production budget](Costs.md#by-request) · 109,597 tokens · €0.80 at the central API rate assumptions.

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

[Estimated production budget](Costs.md#by-request) · 623,723 tokens · €3.95 at the central API rate assumptions.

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

[Estimated production budget](Costs.md#by-request) · 566,628 tokens · €3.08 at the central API rate assumptions.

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

[Estimated production budget](Costs.md#by-request) · 376,100 tokens · €2.30 at the central API rate assumptions.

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

[Estimated production budget](Costs.md#by-request) · 293,437 tokens · €1.75 at the central API rate assumptions.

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

## Protocol for future iterations

For each new version, append a dated experiment record before publishing. Preserve the previous scene as a separate version and keep the comparison views at matched focal length, pose, crop, lighting and resolution where the test permits. Separate direct measurements, human judgments and unknowns. Record failed trials as well as successful ones, and keep the same reference for comparisons unless the reference itself is the test variable.

| Field | Record for each new test |
| --- | --- |
| ID, date and parent | Version, UTC/local timezone, preceding commit and scene. |
| Hypothesis and acceptance criteria | One primary variable; explicitly list what should remain unchanged. Set measurable pass/fail conditions before the run. |
| Prompt and feedback | Original prompt; corrections and human validation, with translations identified. |
| Environment | Exact AI model and reasoning effort when exposed; Blender version, plugin version, tools actually invoked, source script and reference filenames. |
| Resource use | Start/end timestamps, active inference, render duration, input/output/cached tokens and actual API cost when reported. Mark missing values as unavailable. |
| Test design | Comparable front/profile/rear render, close-ups, neutral mesh view, relevant numerical checks and identical camera settings when possible. |
| Observations | Before/after artifact links, measured values and units, human review plus failures or regressions. |
| Decision | Pass, partial, fail or not tested; remaining defects and scope of the next iteration. |

For a face-only run, use reference alignment, ear connectivity, boundary groups, topology counts and expression checks. For a rig run, use reproducible pose samples, deformation inspection and constraint checks. For animation, compare contact, intersections, motion continuity and timing across full playback. A lower polygon count alone is not a pass criterion.

---

[Continue to the component-by-component mesh atlas →](Mesh.md)


## V6

**Published 18 December 2026 · Independent rebuild.** The V6 instruction explicitly set V5 aside. The production record below summarizes the review sequence. The individual checkpoint images, the decisions and their cost scenarios are collected in the [V6 guide](V6.md).

| Review | What Kléber asked to change | What the next review showed |
| --- | --- | --- |
| C01–06 | Start from the references with a MetaHuman head. Check the sockets, cheekbones and jaw before adding hair. | The first moving portrait exposed hard transitions between individual corrections. |
| C07 | Blend the brow, cheek and lower face into their surroundings. | [Displacement maps](V6-Mesh.md#how-broad-was-each-edit) show a broad adjustment involving 98.4% of base vertices above the 0.01 mm threshold. |
| C08–10 | Keep the chin and width. Follow the drawn jaw line. Bring the recessed lip corners forward. | [Profile and mouth views](images/v6/detail/structure.jpg) isolate the hollow behind the chin and the short dark creases at either end of the lips. |
| C11–16 | Try a realistic complexion, then recover the stylised appearance and soften the glassy gaze. | [Same-feature crops](images/v6/detail/skin.jpg) document the change in texture, reflected light and iris colour. The C14 volume lattice changes the result despite identical base head coordinates. |
| C17–22 | Match the T-pose and build an independent outfit with visible weave. | [The cape comparison](images/v6/detail/cloth.jpg) separates the material change from the earlier work on straps, soles and seams. |
| C23–24 | Continue through the invocation and check the interaction of both hands. | [Playback](V6-Motion.md) exposed spikes during sleeve flexion. Turning off even thickness on the affected shells corrected them. A small glove overlap remains. |
| Delivery | Render in 1080p, then make one 4K mid-thigh portrait with the spell visible. | [Landscape film](../Projets/Astreline/V6/Rendus/Astreline-V6-C24-Invocation-1080p.mp4) and [frame 73 still](../Projets/Astreline/V6/Rendus/Astreline-V6-C24-Invocation-Cowboy-4K.png) use separate camera framing. |

**Controlled comparisons.** C08–09 uses a common profile crop. C15–16 uses the same eye detail framing. C20–21 uses matching textile views at different source resolutions. The V4 and V6 colour portraits differ in angle and lighting, so their overlay illustrates appearance without isolating the effect of geometry. The two performances align at elapsed time. They have different camera paths and poses.

**What remains unknown.** There is no independent likeness score or recoverable per-call bill. [Low, central and high scenarios](V6-Costs.md) estimate the work from production artifacts. They cannot establish actual spending or separate every individual intervention.
