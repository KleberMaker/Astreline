# How the invocation changed

[Project overview](../README.md) · [Study the stills](#five-tests-behind-the-gesture) · [Inspect the timing](#why-the-gesture-feels-staggered)

Watch the open palm at **3.00 seconds**. V5 cuts to a closer view just as the hand begins to dominate the shot. V6 stays wide. You can follow the same hand while watching the staff tip, the planted feet and the moving hem.

[![The first 5.5 seconds of the V5 and V6 invocations side by side. V5 cuts at three seconds. V6 follows a single camera arc.](images/v6/motion/invocation.gif)](images/v6/motion/invocation.gif)

The preview uses every third source frame, starting at frame 1, for 8 samples per second at original speed. The gold tick marks the V5 cut. Both panels preserve their portrait framing at equal image height. This aligns **elapsed time**. The performances have different beats, lens choices, lighting and character scale. GIF palettes also lose subtle gradients. Use the films to inspect materials and motion at 24 fps.

| Film | Duration | What to watch |
| --- | --- | --- |
| [V5 · 2160 × 3840](../Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4) | 144 frames · 6 s | A full-body lift, then a second camera on the palm at frame 73. The film includes another half second beyond the comparison. |
| [V6 C24 · 576 × 832](../Projets/Astreline/V6/Rendus/Astreline-V6-C24-Invocation.mp4) | 132 frames · 5.5 s | The portrait test used for the right panel. The camera moves through a 30° arc while the staff stays in view. |
| [V6 C24 · 1920 × 1080](../Projets/Astreline/V6/Rendus/Astreline-V6-C24-Invocation-1080p.mp4) | 132 frames · 5.5 s | A separate landscape render with room around the ground ring and staff. Look for the moving turquoise light on the glove. |

## Five tests behind the gesture

[![Fifteen labeled frame crops compare the C12 blink, C19 hem, C20 pendant, C23 grip and C24 invocation.](images/v6/motion/motion-studies.jpg)](images/v6/motion/motion-studies.jpg)

Each row uses the same crop across three saved renders. Frame numbers restart in each study. A frame's time in seconds is `(frame − 1) / 24`.

1. **Expression.** The [C06 moving portrait](../Projets/Astreline/V6/Rendus/Astreline-V6-C06-1080p.mp4) shows the face across several angles. The [C12 expression study](../Projets/Astreline/V6/Rendus/Astreline-V6-C12-Expressions-1080p.mp4) holds the camera still. Compare the eyelids at frame 56 with the lifted cheeks and lip corners at frame 96.
2. **Fabric.** In the [C19 gust test](../Projets/Astreline/V6/Rendus/Astreline-V6-C19-Mouvement.mp4), the legs stay still. The gold edge on screen right flares at frame 25. The opposite side opens at frame 48. A damped spring calculation at 192 Hz drives the garment bones and saves editable keyframes.
3. **Accessories.** The [C20 belt study](../Projets/Astreline/V6/Rendus/Astreline-V6-C20-Mouvement.mp4) moves closer. Track the turquoise pendant relative to the upper buckle as the pouch changes angle. The pendant and pouch use separate pivots.
4. **Grip.** C23 rehearses the pose before adding the prop. The fingers close around a 28 mm grip at frame 42. The free hand turns up by frame 69. These are three pose checks from the 93-bone body and outfit rig.
5. **Invocation.** C24 binds the staff to the right hand and the glowing spiral to the left. The crystal in the staff and the crystal above the palm move independently. Follow the widening hem and the bag as the arm rises and settles.

## Why the gesture feels staggered

[![The palm crystal rises 34.07 cm at frame 74. The right-hand grip reaches its peak five frames later.](images/v6/motion/c24-heights.svg)](images/v6/motion/c24-heights.svg)

The crystal above the left palm reaches its highest point at **frame 74**. The grip on the staff peaks at **frame 79**, roughly 0.21 seconds later. The crystal measurement includes the motion of the spell relative to the hand. It measures the visible effect rather than wrist travel alone.

[Download the 132 world-space samples](images/v6/motion/c24-heights.csv). The CSV records each object's height in centimetres above the scene origin, rounded to 0.01 cm. The chart subtracts each series' starting height. The staff tip moves from 0.59 cm above the floor to 13.31 cm at frames 78–79.

### A defect the stills missed

When the left elbow bent, a fold in the linen cuff produced a bright line across the frame. At frame 64 the longest evaluated edge in that cuff measured **2,326.4 mm**. Disabling **Even Thickness** on the folded geometry in Blender's Solidify modifier brought the same measurement down to **5.8 mm**. Frames 41, 64 and 117 are useful checks for this problem.

The outfit follows bones and keyed secondary motion. A changed pose still needs a contact check, especially where the glove closes around the staff. The two shots in V5 make the fingers easier to read. The continuous shot in V6 makes slips at the feet or hand easier to catch.
