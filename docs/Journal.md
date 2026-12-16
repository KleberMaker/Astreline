[Astreline](../README.md) / **Prompt journal** · [Blender guide](Blender.md)

# From the first pose to the last frame

The original requests were written in French. The quotations below are English translations, grouped by the render that survives for each stage. The first request was repeated with a tool preference. The follow-up about rebuilding the face belongs to that same first version. There is one saved V1 result for those requests.

[First pose](#v1) · [Camera orbit](#orbit) · [Rig](#v2) · [Head](#v3) · [Costume](#v4) · [Invocation](#v5)

## V1

### Matching the illustration

> Create a 3D model from this reference image. Give the glowing elements their own light effects. Keep the 3D model as close as possible to the reference.

> Use SVG & 3D Design.

> Please start over with an empty model, without using an existing face asset.

[![Three views of the original model. The staff, braid and open hand establish the silhouette.](images/turnaround-v1.jpg)](../Projets/Astreline/V1/Rendus/Astreline-Trois-Vues.png)

The initial illustration gave the project three landmarks. The staff rises above the head, the braid falls across one shoulder and a small blue spell hangs over the open hand. The first pass built those shapes directly in a posed figure, including the face. The back view shows how the gold trim and split coat continue around the body.

The staff, jewellery and hand spell each have an intensity control. They can change independently while the figure holds its pose. The first model has no armature.

[Full portrait](../Projets/Astreline/V1/Rendus/Astreline.png) · [Three views](../Projets/Astreline/V1/Rendus/Astreline-Trois-Vues.png) · [Blender scene](../Projets/Astreline/V1/Astreline.blend) · [Model construction](../Projets/Astreline/V1/forge.py)

## Orbit

### The first motion test

> Could you make a short video with the camera moving around the character and animate the light effects on the staff and the hand?

[![The camera sees the front, first profile, back and opposite profile at frames 1, 49, 92 and 151.](images/orbit.jpg)](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/Travelling/Rendus/Astreline-Travelling.mp4)

The camera circles the fixed V1 figure once. The staff crystal pulses, the jewellery catches light and small filaments move around the palm. In the rear view the coat lining and the braid take over the silhouette. The last exported frame is 192. Frame 193 matches the start, so looping the video avoids holding the first pose twice.

[Watch the eight-second orbit](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/Travelling/Rendus/Astreline-Travelling.mp4) · [Blender scene](../Projets/Astreline/Travelling/Astreline-Travelling.blend) · [Camera and light curves](../Projets/Astreline/Travelling/orbit.py)

## V2

### Rebuilding for animation

> What would you need to make this a more detailed, rigged character asset?

> I put the three sheets in the Astreline folder. Maybe start with just the character. We can come back to the clothes later.

> If it would give a better result, feel free to start completely from scratch.

The construction sheets show the [body](../Projets/Astreline/References/Corps.png), [bare head](../Projets/Astreline/References/Visage.png) and [hair](../Projets/Astreline/References/Coiffure.png) from the front, side and back. They provided the guide for the new T-pose.

[![V2 in a graphite suit, with arms outstretched in front, side and back views.](images/turnaround-v2.jpg)](../Projets/Astreline/V2/Rendus/Astreline-V2-Trois-Vues.png)

A close-fitting graphite suit makes the shoulders, elbows and hips easy to read. The new rig has 74 bones, with FK and IK controls for the limbs, individual fingers, a gaze target and seven bones along the braid. The short test starts and ends in a T-pose. At frame 19 Astreline blinks. At frames 32 and 44 the elbows bend and the fingers change shape.

[![V2 hair study showing the braid and the side and rear volumes.](images/hair.jpg)](../Projets/Astreline/V2/Rendus/Astreline-V2-Coiffure.png)

With the hair visible, the ear looked plausible from a distance. Hiding the hair exposed the gap beside the lobe. That observation narrowed the next request to the head.

[Gesture test](../Projets/Astreline/V2/Rendus/Astreline-V2-Geste.png) · [Head without hair](../Projets/Astreline/V2/Rendus/Astreline-V2-Visage.png) · [Blender scene](../Projets/Astreline/V2/Astreline-V2.blend) · [Armature source](../Projets/Astreline/V2/Sources/armature.py)

## V3

### A closer look at the ear

> Using the current 3D model and SVG & 3D Design, focus exclusively on making the face and head match the reference. I want clean, realistic topology. The ear looks like it is half floating. The facial features are still a little off. I can send the references again if needed.

[![Reference, V2 and V3, viewed from the front and in profile.](images/faces.jpg)](images/faces.jpg)

In profile, follow the lower edge of the ear into the jaw. In V2 the ear was a separate piece. In V3 the outer rim, inner folds and lobe all connect directly to the head. From the front, compare the eyelid shape, lip volume and chin. Some differences remain, particularly around the inner ear and the angle of the eyebrows. The renders use different lighting and framing, so this is a visual comparison of form.

[![The V3 head in wireframe, with detail views of the ear and facial loops.](images/topology.jpg)](../Projets/Astreline/V3/Rendus/Astreline-V3-Topologie.png)

The unsubdivided head has **18,564 quadrilateral faces** in one connected surface. Four openings remain at the base of the neck, inside the mouth and beneath the two eyelids. The eyes, teeth, lashes and brows are separate. Ten shape keys sit alongside the rest shape. The same head topology continues into V4 and V5.

[![The V3 expression test, from left to right, rest, blink and smile.](images/expressions.jpg)](../Projets/Astreline/V3/Rendus/Astreline-V3-Expressions.png)

*Rest, blink and smile. The V3 scene opens with the hair hidden. Enable collection 04 to see the braid again.*

[Reference and V3 from three angles](../Projets/Astreline/V3/Rendus/Astreline-V3-Comparatif.png) · [Finished head](../Projets/Astreline/V3/Rendus/Astreline-V3-Visage.png) · [Blender scene](../Projets/Astreline/V3/Astreline-V3.blend) · [Ear construction](../Projets/Astreline/V3/Sources/oreilles.py)

## V4

### Bringing back the costume

> That’s better. Add the clothes and make a render.

[![V4 costume in T-pose. The back view shows the gold sun and the layered panels of the coat.](images/turnaround-v4.jpg)](../Projets/Astreline/V4/Rendus/Astreline-V4-Trois-Vues.png)

The V1 design returns on the V3 rig. The gold edging runs along the cape, the belt holds a pouch and a small bottle, and the staff follows the right hand. The pose in the presentation scene is editable. The separate library character opens in a neutral T-pose.

[![V1 in its original pose, V4 in its rigged presentation pose and V5 raising the staff.](images/silhouettes.jpg)](../Projets/Astreline/V4/Rendus/Astreline-V4-4K.png)

Across these three frames, look at the angle of the right elbow and the space between the staff and the face. The V4 rig makes it possible to move the hand while keeping the grip attached. The coat follows the skeleton and a separate control lifts the train. Extreme poses may need manual adjustments to keep the panels clear of the legs.

[Full costume portrait](../Projets/Astreline/V4/Rendus/Astreline-V4-4K.png) · [Blender scene](../Projets/Astreline/V4/Astreline-V4.blend) · [T-pose character](../assets/Modeles/Personnages/Astreline/Revisions/V4/Astreline-V4-Asset.blend) · [Costume source](../Projets/Astreline/V4/Sources/creation.py)

## V5

### Giving the gesture six seconds

> Now that the model is rigged, could you make a short animation? She doesn’t have to walk. Just have her move her staff and her hands.

> Take your time, two to three seconds per shot.

[![The staff lifts, touches the floor, then the crystal forms and rises above the hand.](images/shots.jpg)](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4)

| Shot | Time | Frames | What to watch |
| --- | --- | --- | --- |
| A · The staff | 0–3 s | 1–72 | Her feet stay planted. She follows the staff upward with her eyes. The tip is high at frame 42 and returns to the floor at 59. |
| B · The palm | 3–6 s | 73–144 | A closer camera follows her left hand. Light gathers at frame 102. By 119 her fingers open and the crystal floats above the palm. Her gaze lifts at the end. |

The braid and the coat move with a slight delay. The crystal, orbiting threads, sparks and light intensities have their own animation curves. The standalone action carries the performance on the rig. The full scene adds the two camera moves and the spell.

[Watch Invocation in 4K](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4) · [Blender scene](../Projets/Astreline/V5/Astreline-V5.blend) · [Standalone action](../assets/Animations/Personnages/Astreline/Astreline-Invocation-Action.blend) · [Hand animation](../Projets/Astreline/V5/Sources/mouvement.py) · [Spell source](../Projets/Astreline/V5/Sources/magie.py)

[Back to overview](../README.md) · [Open the rig and apply the action](Blender.md#reuse-the-action)
