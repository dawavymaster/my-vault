---
title: Texturing eyes — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/creating/texturing-eyes.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/texturing-eyes.md
license: CC-BY-4.0 prose; MIT code samples
---

# Texturing eyes

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/texturing-eyes.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

You can apply a fully opaque texture to the eyes to achieve a more non-human visual effect for your character. Before editing the eye textures, join the two eye objects to texture them both at the same time. Then texture paint the entire eye, starting with the outer eye, moving to the inner eye, and finishing with the pupil.

To texture your eye mesh objects:

1.  If you haven't already, [increase the texture image resolution](texturing-setup.md#set-texture-resolution).
1.  In the Outliner, toggle the **Hide in Viewport** option for the `Head_Geo`, `LowerTeeth_Geo`, `Tongue_Geo`, and `UpperTeeth_Geo`. Leave the eye mesh objects visible.

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing_01.mp4)


1.  In **Object** mode, hold <kbd>Shift</kbd> and click on both `LeftEye_Geo` and `RightEye_Geo`, then right-click and select **Join** (<kbd>Ctrl</kbd><kbd>J</kbd>; <kbd>⌘</kbd><kbd>J</kbd>) from the contextual menu to join the objects. The two objects merge using the name of the last object selected.

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing_02.mp4)


1.  Switch to the **Texture Paint** tab, then with the **Draw** tool active, set the following brush settings in the tool sidebar for the outer eye shadow.

    1. In **Brush Settings**, set **Radius** to **50px** and **Strength** to **1.0**.
    1. In **Color Picker**, set **Color** to black.

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing-Shadow-Settings.png)

1.  Completely paint the eye objects black. This serves as the basis for the outer eye shadow.

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing_03.mp4)


1.  With the **Draw** tool active, set the following brush settings in the tool sidebar for the outer eye color:

    1. In **Brush Settings**, set **Radius** to **75px** and **Strength** to **1.0**.
    1. In **Color Picker**, set **Color** to a deep yellow.

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing-Outer-Brush-Settings.png)

1.  In the **Texture Paint** tab's 2D view window, line up your cursor to the center of the UV map that corresponds to the eye texture. Click 4-6 times on the center of each eye to create an outer eye color over the base shadow.

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing_04.mp4)


1.  For visibility, enable `Head_Geo` visibility and reorient the camera to a front-facing view.
1. Paint the inner eye color using the following suggestions:

    1.  Click the **X Symmetry** button to enable symmetry. Toggle this off if creating asymmetrical assets.

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing-X-Symmetry.png)

    1.  In **Viewport Overlays** settings, enable **Wireframe geometry view**. You can toggle this overlay off when spot checking your visual elements.

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing_05.mp4)


        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing-Wireframe-Toggle.png)

    1.  Update your brush settings in the tool sidebar for the inner eye:

        1. In **Brush Settings**, set **Radius** to **5px**. You can quickly change this radius as you paint by holding <kbd>F</kbd>.
        1. In **Color Picker**, set **Color** to red.

           [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing-Inner-Eye.png)

        [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing_06.mp4)


    1.  Periodically make the head mesh visible to ensure your eye texture works with the rest of the model.

1. Update your brush settings in the tool sidebar for the pupils:

    1. In **Brush Settings**, set Radius to **5px**. You can quickly change this radius as you paint by holding <kbd>F</kbd>.
    1. In **Color Picker**, set **Color** to a bright red.

       [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing-Pupil-Brush-Settings.png)

1. Using the **Brush** tool, paint the pupils of your model.
    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing_07.mp4)

1. After completing your texture painting, switch back to **Edit** mode.
1. Hold <kbd>Shift</kbd>, click on both of your eye objects, press <kbd>P</kbd>, and select **By Loose Parts** from the contextual menu to separate the two meshes.
1. Rename your remaining mesh to the original `RightEye_Geo` or `LeftEye_Geo` name.
    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Texturing_08.mp4)

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
