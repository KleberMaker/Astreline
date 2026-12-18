# Astreline up close · V4 and V6

[Project overview](../README.md) · [Face](#face) · [Hair](#hair) · [Cloth](#cloth) · [Accessories](#accessories) · [Invocation](#invocation) · [V6 cost evidence](V6-Costs.md)

V4 and V6 share a swept fringe, a side braid, turquoise stones and crossed belts. In V6 the most revealing changes are easier to miss. Look at the shadow under the jaw, the size of the reflection in the eye and the weave **between** the gold threads.

[![V4 and V6 C24 portraits above matching waist details. Both use crossed leather belts. V6 has a taller collar and a more prominent metal shoulder ornament.](images/v6/detail/v4-v6.jpg)](images/v6/detail/v4-v6.jpg)

**How to read these plates.** Select any image to open the larger JPEG. Each panel uses a cropped and resized project render. C01 through C24 are checkpoints within V6. The V4 study looks up at the face, while the C24 portrait is closer to eye level and has a blue rim light. Use this pair to compare design choices. For small changes in shape and finish, the closer comparisons below are more reliable.

## Face

### What changed when the jaw was already wide enough?

At C05, compare the two images of the same head. Brow colour and cheek shading make the planes look sharper even before the next sculpt. C07 softened the transitions around the eye sockets, cheekbones and lower face.

[![C01 base, C05 clay and shaded views, and C07. Paired close-ups below show the C08 and C09 jaw profiles and the C09 and C10 lip corners.](images/v6/detail/structure.jpg)](images/v6/detail/structure.jpg)

The two bottom pairs show how a precise review changed the next edit.

- **C08 → C09.** The chin position and maximum width already worked. In profile, the lower edge turned up too early behind the chin. C09 filled that shallow hollow so the edge runs straighter towards the ear.
- **C09 → C10.** The ends of the mouth looked tucked into the cheeks. Bringing the corners forward shortened the dark pockets on either side while keeping the centre of the lips familiar.

### How much texture does a stylised face need?

Follow one column from the portrait to the enlarged eye and lips. Then compare a single row across checkpoints. Between C15 and C16, look for the change in the iris.

[![Five portrait crops with enlargements of the same eye and mouth at C11, C13, C14, C15 and C16. The cyan iris softens and fine ridges return to the lips.](images/v6/detail/skin.jpg)](images/v6/detail/skin.jpg)

| Checkpoint | What to look for |
| --- | --- |
| C11 | Mottled cheek colour, fine skin relief and pronounced lines on the lower lip. |
| C13 | Smoother colour across the cheek, isolated freckles and a bright turquoise iris. The smooth lower lip catches one broad highlight. |
| C14 | A broader transition from lower lid to cheek and a softer chin. The eye reflection stays within the iris. |
| C15 | Fine vertical lines break up the sheen on the lower lip. A scattering of freckles crosses the nose. |
| C16 | A dimmer reflection and warmer inner ring soften the contrast with the pupil. The lips remain close to C15. |

The saved face textures explain part of the trade-off. The C11 colour and surface maps are each 4,096 × 4,096 pixels, with an 8,192 × 8,192 relief map. C13 and C15 each use three 4,096 × 4,096 maps. C15 brings back local detail at the same map dimensions as C13. The renders combine shape, material and lighting.

## Hair

[![C10 and C12 profiles compare hair masses from forehead to nape. C22 details show the hanging earring and clasp on the braid.](images/v6/detail/hair.jpg)](images/v6/detail/hair.jpg)

Trace the hair above the ear. In C10 several parallel bands run from the forehead into the back of the head. In C12 a shorter lock crosses those bands, the crown separates into larger overlapping shapes and the rear twist catches a rim of light. By C22 the earring has a clear opening below the ear. The braid clasp repeats the diamond shape at the neck.

## Cloth

[![C18 through C21 shoulder layers, followed by paired C20 and C21 views of the gold edging and embroidered sun on the cape.](images/v6/detail/cloth.jpg)](images/v6/detail/cloth.jpg)

Start at the shoulder. The C18 fitted layer has a seam running out from the collar. C19 covers it with a cape and a plain metal shoulder plate. C20 adds raised ornament. At C21 the violet cloth itself carries a repeating pattern.

The lower pairs use the same Blender detail cameras across C20 and C21. Use the curved gold edging as a landmark. The C21 trim has fine transverse ridges, and the weave underneath changes direction with the panel. On the back, the sun still reads from a distance. Up close, the dimmer damask pattern fills the spaces around it. The source renders have different pixel dimensions, so compare the pattern and placement before judging sharpness.

## Accessories

[![C19 and C20 details of a pouch and hanging crystal, a flat boot and heeled boot, and the strapped fingerless glove.](images/v6/detail/hardware.jpg)](images/v6/detail/hardware.jpg)

The boot shows a change in **silhouette**. At C20 the sole lifts into an arch and the heel stands clear of the forefoot. The pouch and glove show changes in **finish**. Look for stitches around the flap, a star-shaped clasp, two buckles below the wrist and an extra leather panel across the hand. The open hand gives a clear view of the seams around the thumb.

## Invocation

[![C24 close-ups of fingers wrapped around the staff and the spell above the open palm. A wider strip shows both hands in the same shot.](images/v6/detail/invocation.jpg)](images/v6/detail/invocation.jpg)

The grip study shows where the fingertips cross the spiral wrapping. The other hand opens beneath the crystal, leaving a gap between the fingertips and the light trail. The bottom strip shows what survives at the wider framing of the final 4K render. The angle of each wrist and the two different hand shapes are still easy to read, even as the individual stitches recede.

<details>
<summary>Source renders and comparison method</summary>

The plate numbers refer to the top-right label on each image. These are source names from the production archive. The linked JPEGs contain the corresponding crops.

| Plate | Source material |
| --- | --- |
| 01 | V4 `controlPortrait2` and `Astreline-V4-4K`, V6 `C24-Portrait` and `C24-Invocation-Cowboy-4K`. |
| 02 | C01 and C05 front studies, C05 and C07 studio portraits, C08 and C09 profiles, and the front pair from `C10-Levres`. |
| 03 | `C11-Face` and the C13–C16 `Visage` portraits. Each eye and mouth is enlarged from the portrait directly above it. Texture sizes come from the original `Teint`, `Surface` and `Relief` PNG files. |
| 04 | C10 and C12 profiles, C22 `Boucle` and `Sceau` studies. |
| 05 | `C18-Details`, C19–C21 shoulder studies and the C20–C21 `Tissage` and `Broderie` cameras. |
| 06 | C19–C20 `Fermoir`, `Cambrure` and `Main` pairs. |
| 07 | `C24-Prise` at upper left. Both remaining views come from the same 4K cowboy shot. |

</details>
