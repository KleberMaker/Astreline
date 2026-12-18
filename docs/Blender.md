[Astreline](../README.md) / [Conversation journal](Journal.md) · [Mesh atlas](Mesh.md) / **Blender guide**

**V6** · [Open the animated wardrobe study](V6.md#open-the-blender-study) with its geometry library. The rig controls below apply to the earlier builds.

# Working with Astreline

All files were checked in **Blender 5.3.0**. Open a scene for its cameras and lighting. Choose a character asset to pose the model in a new scene. The files are self-contained and use native Blender data. The Python scripts are optional.

## Choose a starting point

| Goal | File | What opens |
| --- | --- | --- |
| Play the finished animation | [Astreline-V5.blend](../Projets/Astreline/V5/Astreline-V5.blend) | Two camera shots, the performance and the spell |
| Pose the dressed mage | [Astreline-V4-Asset.blend](../assets/Modeles/Personnages/Astreline/Revisions/V4/Astreline-V4-Asset.blend) | Neutral T-pose with the costume and hidden props |
| Inspect the face | [Astreline-V3.blend](../Projets/Astreline/V3/Astreline-V3.blend) | Close-up cameras, hair hidden and a short face test |
| Start with the revised head and a simple suit | [Astreline-V3-Asset.blend](../assets/Modeles/Personnages/Astreline/Revisions/V3/Astreline-V3-Asset.blend) | The V3 character in FK with the hair visible |
| Compare the original rig | [Astreline-V2-Asset.blend](../assets/Modeles/Personnages/Astreline/Revisions/V2/Astreline-V2-Asset.blend) | The first T-pose and earlier head |
| Study the initial silhouette | [Astreline-Asset.blend](../assets/Modeles/Personnages/Astreline/Astreline-Asset.blend) | Fixed V1 pose with light controls |

On GitHub, use **Download raw file** on a `.blend` file page. For the entire project, clone the repository. The folder layout keeps the original French paths used by the build scripts.

```sh
git clone https://github.com/KleberMaker/Astreline.git
cd Astreline
```

## Play the two shots

Open the [V5 scene](../Projets/Astreline/V5/Astreline-V5.blend) and go to frame 1. Use **Numpad 0** to enter camera view and **Space** to play. Jump to frame **42** to see the staff raised and to **119** for the crystal above the palm. Frames 72 and 73 straddle the cut. Use **F12** to see the final lighting and composited glow. Solid viewport shading is designed for posing.

[![Astreline at four key moments, lift, contact, gather and release.](images/shots.jpg)](images/shots.jpg)

The [orbit scene](../Projets/Astreline/Travelling/Astreline-Travelling.blend) uses the V1 model. The light controls are on the object `ASTRELINE | Lumières`. Its properties `Prisme`, `Bijoux` and `Sort` control the staff, the jewellery and the hand spell respectively.

## Reuse the action

1. Open a copy of the [V4 library character](../assets/Modeles/Personnages/Astreline/Revisions/V4/Astreline-V4-Asset.blend). To add it to another file, use **File → Append**, open the file, enter **Collection** and select the top-level Astreline character collection. This keeps the armature and clothing together.
2. In the Outliner, enable the screen and camera icons on collection `10   Astrolabe et magie`. The staff and the original hand effect are hidden in the neutral asset.
3. Use **File → Append** again. Open [Astreline-Invocation-Action.blend](../assets/Animations/Personnages/Astreline/Astreline-Invocation-Action.blend), choose **Action** and append the action containing `Éveil astral`. This small file contains motion data only.
4. Select the Astreline armature. In **Dope Sheet → Action Editor**, choose the appended action and its rig slot. Set the range to **1–144** at **24 fps**. Play the animation.
5. For the original moving cameras, floating crystal, particles and light curves, open the [complete V5 scene](../Projets/Astreline/V5/Astreline-V5.blend). Those effects use additional objects, materials and lamps.

For recurring use, add the repository’s [assets directory](../assets) under **Preferences → File Paths → Asset Libraries**. The [catalog file](../assets/blender_assets.cats.txt) groups the characters and animations.

## Rig controls

Select the armature and switch to **Pose Mode**. Press **Shift + Alt + Z** if you need to restore overlays. The armature's **Object Properties → Custom Properties** contains the IK switches and facial controls. The original French identifiers are kept so the drivers and action curves continue to resolve.

| Control or collection | Use |
| --- | --- |
| `IK Bras` and `IK Jambe`, with `.L` or `.R` | A value of 0 uses FK rotations. At 1 the limb follows its IK target. Align the target before switching during a shot. |
| `IK · Main.L`, `IK · Main.R` | Move the hands. The staff follows the right grip. |
| `Pôle · Coude.L`, `Pôle · Coude.R` | Set elbow direction. |
| `Regard` and `Cible œil` | Aim both eyes together, then adjust convergence per eye. |
| `Cligner`, `Hausser`, `Froncer` | Blink, lift or lower each brow using the left and right properties. |
| `Sourire`, `Mâchoire`, `Moue`, `Arrondir` | Smile, open the jaw, pout or round the lips. |
| `Tresse.01` through `Tresse.07` | Pose the braid. Check that the hair clears the neck and collar. |
| `Brise` | Lift the coat train from rest at 0 to its full shape at 1. |
| Collections `04`, `09` and `10` | Hair, costume and magical props respectively. |

The braid uses bones. The coat uses the skeleton and a driven shape key. Both can require manual adjustments for large movements. The production files contain no baked cloth simulation.

## Inspect the head

[![V3 front, three-quarter and hair-on renders.](images/head.jpg)](../Projets/Astreline/V3/Rendus/Astreline-V3-Visage.png)

Open V3 and select the head object beginning with `Tête`. In Edit Mode use the selection groups to isolate the ear attachment, eyelids, nose or lips. The base mesh has four intentional openings. They sit at the neck, at the mouth and beneath each eyelid. Toggle collection `04` to see the hair. Go to frames 1, 19 and 32 to compare the neutral expression, blink and smile.

## Verification

Run this from the repository root with Blender 5.3 available on your path. It opens the files in a background process and exits without saving changes.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python tools/check.py
```

The [check script](../tools/check.py) reads six scenes and four character assets, then loads the standalone action onto V4. It checks linked libraries, missing image files, bone counts, the base head mesh and the camera cut. It also compares 11 bone positions at 13 sample frames. The maximum measured difference between the V4 action playback and the V5 scene was **0.00013 mm** in the release check. This tests sampled positions. It does not evaluate cloth intersections or the final pixels.

## Source map

These are the Blender Python scripts used during production. Start from the saved scenes to explore the results. Run build scripts only in a working copy because their export modes can overwrite the corresponding scenes, assets or videos. Some render scripts select OptiX or a GPU compositor and may need a different device for another machine.

| Stage | Entry point | Details |
| --- | --- | --- |
| V1 | [forge.py](../Projets/Astreline/V1/forge.py) | Creates an empty scene and builds the face, clothing and [staff](../Projets/Astreline/V1/sceptre.py). |
| Orbit | [orbit.py](../Projets/Astreline/Travelling/orbit.py) | Adds the orbit and animated lighting to the V1 scene. |
| V2 | [creation.py](../Projets/Astreline/V2/Sources/creation.py) | Builds the new body, [armature](../Projets/Astreline/V2/Sources/armature.py) and [test gesture](../Projets/Astreline/V2/Sources/animation.py). |
| V3 | [tete.py](../Projets/Astreline/V3/Sources/tete.py) | Opens V2, rebuilds the [ear](../Projets/Astreline/V3/Sources/oreilles.py) and [eyelids](../Projets/Astreline/V3/Sources/paupiere.py), then creates [expression controls](../Projets/Astreline/V3/Sources/mouvements.py). |
| V4 | [creation.py](../Projets/Astreline/V4/Sources/creation.py) | Opens V3 and fits the [coat panels](../Projets/Astreline/V4/Sources/pans.py), [cape](../Projets/Astreline/V4/Sources/capeline.py) and [accessories](../Projets/Astreline/V4/Sources/accessoires.py). |
| V5 | [creation.py](../Projets/Astreline/V5/Sources/creation.py) | Opens V4 and adds [movement](../Projets/Astreline/V5/Sources/mouvement.py), [cameras](../Projets/Astreline/V5/Sources/cameras.py), [lighting](../Projets/Astreline/V5/Sources/eclairage.py) and [magic](../Projets/Astreline/V5/Sources/magie.py). |

The `Etudes` directories contain the thumbnails used for Blender asset previews. Intermediate render sequences are excluded. [rendu.py](../Projets/Astreline/V5/Sources/rendu.py) produces the V5 frame sequence. [assemblage.py](../Projets/Astreline/V5/Sources/assemblage.py) encodes it into the final MP4.

[Back to overview](../README.md) · [See the prompts and renders](Journal.md)
