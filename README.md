![Astreline, from illustration to invocation. A still from the second shot, with the crystal floating above her palm.](docs/images/cover.jpg)

# Astreline

Astreline began as a mage in a single illustration, one hand around a staff and the other holding a curl of light. The first Blender model could hold that pose. By the fifth version she could lift the staff, set it down, follow a crystal with her eyes and let it rise from her palm.

**[Watch the final animation in 4K](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4)** · **[Download the animated scene](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Astreline-V5.blend)** · [Read the prompt journal](docs/Journal.md) · [Use the rig in Blender](docs/Blender.md)

## Two ways to bring a pose to life

| Camera orbit · 8 seconds | Invocation · 6 seconds |
| :---: | :---: |
| [![A camera circles the fixed V1 model while the staff and spell glow.](docs/images/orbit.gif)](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/Travelling/Rendus/Astreline-Travelling.mp4) | [![Astreline raises her staff, then opens her left hand to release a glowing crystal.](docs/images/invocation.gif)](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4) |
| The camera makes one full turn. The light on the staff pulses as the hand trails move. | The rig drives the gesture. A cut at three seconds brings the left hand and the spell into close-up. |
| [4K MP4](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/Travelling/Rendus/Astreline-Travelling.mp4) · [Orbit scene](Projets/Astreline/Travelling/Astreline-Travelling.blend) | [4K MP4](https://raw.githubusercontent.com/KleberMaker/Astreline/main/Projets/Astreline/V5/Rendus/Astreline-V5-Invocation-4K.mp4) · [Invocation scene](Projets/Astreline/V5/Astreline-V5.blend) |

Both videos are silent, vertical **2160 × 3840** renders at **24 fps**. The looping previews above use fewer frames. Select either preview for the full MP4.

## Five versions, six milestones

The prompts below are condensed English translations. The [illustrated journal](docs/Journal.md) pairs each request with the corresponding renders and explains which changes carried forward.

| Milestone | What the prompt asked for | Result | Blender |
| --- | --- | --- | --- |
| [V1](docs/Journal.md#v1) | Match the illustration, build the face from scratch and light the crystals. | [Fixed pose](Projets/Astreline/V1/Rendus/Astreline.png) · [Three views](Projets/Astreline/V1/Rendus/Astreline-Trois-Vues.png) | [Scene](Projets/Astreline/V1/Astreline.blend) |
| [Orbit](docs/Journal.md#orbit) | Move the camera around her and animate the light. | [Four angles](docs/images/orbit.jpg) · 192 frames | [Scene](Projets/Astreline/Travelling/Astreline-Travelling.blend) |
| [V2](docs/Journal.md#v2) | Build the character first. Leave the clothing for later. | [T-pose](Projets/Astreline/V2/Rendus/Astreline-V2-Trois-Vues.png) · [Gesture](Projets/Astreline/V2/Rendus/Astreline-V2-Geste.png) · 74 bones | [Scene](Projets/Astreline/V2/Astreline-V2.blend) |
| [V3](docs/Journal.md#v3) | Fix the floating ear and refine the face. | [Head topology](Projets/Astreline/V3/Rendus/Astreline-V3-Topologie.png) · [Expressions](Projets/Astreline/V3/Rendus/Astreline-V3-Expressions.png) | [Scene](Projets/Astreline/V3/Astreline-V3.blend) |
| [V4](docs/Journal.md#v4) | Dress the character and render the result. | [Portrait](Projets/Astreline/V4/Rendus/Astreline-V4-4K.png) · [Costume turnaround](Projets/Astreline/V4/Rendus/Astreline-V4-Trois-Vues.png) | [Scene](Projets/Astreline/V4/Astreline-V4.blend) |
| [V5](docs/Journal.md#v5) | Animate her hands and staff. Give each shot time to breathe. | [Two shots](docs/images/shots.jpg) · 72 frames each | [Scene](Projets/Astreline/V5/Astreline-V5.blend) |

[![The same mage in the original V1 pose, the V4 rigged costume and V5 with the staff raised at frame 42.](docs/images/silhouettes.jpg)](docs/Journal.md#v4)

## The ear that changed the head

The braid hid a problem in V2. From the side, the ear looked partly detached. V3 joined the ear to the head, reshaped the eyelids and lips and carried the new surface into the dressed and animated versions.

[![Front and profile comparison. The reference is on the left, V2 in the middle and V3 on the right.](docs/images/faces.jpg)](docs/Journal.md#v3)

| Head mesh before subdivision | V2 | V3 through V5 |
| --- | ---: | ---: |
| Vertices | 31,901 | 18,730 |
| Quadrilateral faces | 31,490 | 18,564 |
| Triangular faces | 416 | 0 |
| Ear attachment | Separate pieces | Part of the head surface |

The counts cover the head mesh alone. The eyes, teeth, lashes and brows move independently. [Inspect the wireframe](Projets/Astreline/V3/Rendus/Astreline-V3-Topologie.png) or [run the Blender checks](docs/Blender.md#verification).

## Open the project

- **Play the finished scene.** Open [Astreline-V5.blend](Projets/Astreline/V5/Astreline-V5.blend) in Blender 5.3, press Numpad 0 for camera view if needed, then Space. The second camera takes over at frame 73.
- **Start a new animation.** Use the [costumed V4 character in T-pose](assets/Modeles/Personnages/Astreline/Revisions/V4/Astreline-V4-Asset.blend) and the [standalone V5 action](assets/Animations/Personnages/Astreline/Astreline-Invocation-Action.blend). The full V5 scene includes the cameras, crystal and light animation.
- **Study the build.** The [Blender guide](docs/Blender.md) maps the original French control names to their English functions and links to the Python source for each stage.

The scenes are self-contained. No add-on is required for playback. The original filenames, rig identifiers and embedded production notes retain their French names.
