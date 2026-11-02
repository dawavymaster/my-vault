---
title: Blender configuration — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/characters/creating/blender-configurations.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/blender-configurations.md
license: CC-BY-4.0 prose; MIT code samples
---

# Blender configuration

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/characters/creating/blender-configurations.md) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The Blender project files of each template include additional helper configurations that are not included in the raw `.fbx` template files. If you intend on using Blender for your character creation process, it's important to understand the additions included in the `.blend` versions of the template and what they do.

## Hierarchy

The following is a breakdown of what is included in each Blender template file:

<GridContainer numColumns="2">
  

- **Cage**: Contains the character's 15 outer body cage meshes.
- **Joints**: The parent armature object contains the following objects:
  - **Bones** that make up the character's rigging armature.
  - **_Geo** mesh objects that make up the avatar appearance.
  - **_Att** attachment objects that define where accessories attach when equipped.
  - **Animation data** for saving facial animation data and poses.
- **Fill** and **Sun**: These objects are used to provide lighting, allowing you to preview your characters in neutral lighting similar to a Studio baseplate. These are **not** part of the avatar character.



  
[Upstream media: Head-Related Meshes](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Blender-Project-Objects.png)
Blender Project Hierarchy


</GridContainer>

## Disabled objects

When using the template project files for Blender, you might notice some objects, like attachment objects, are permanently hidden in the Viewport even when toggling the **Hide In Viewport** icon [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Visibility-Icon.png). Since attachment objects are often not modified until the end of the character creation process, these objects have **Disable In Viewport** [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Disabled-Icon.png) enabled to make the organization of your project more efficient, especially when bulk toggling object visibility.

If you need access to disabled objects, use the following instructions to access the **Disable In Viewport** toggle:

1. In your Outliner, click the **Filter** dropdown.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Outliner-Filter.png)

2. Enable the **Disable In Viewport** filter.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Outliner-Menu.png)

3. The **Disable In Viewport** icon [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Disabled-Icon.png) now appears next to every object in the Outliner. Toggle the icon to change the Disabled status for your objects.
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Outliner-Disabled-Enabled.png)

## Custom skin tones

The Blender project files include a shader configuration that allows you to preview custom skin tones, similar to how they display in Roblox if users customize their skin tones.

Textures with full or partial transparency allow the underlying [Part.Color](../../../reference/engine/classes/Part.md) to reveal through the applied texture, enabling a user to personalize their avatar character with custom skin tones.

<GridContainer numColumns="2">
  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Texture-Map.png) 
A texture map example that uses low opacity to reveal underlying skin color and full opacity to apply a fully-opaque color to the undergarments, eyebrows, mouth, and eyes.



  
[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/templates/Custom-Skin-Tones.png)
The same avatar character using the same texture map. Each model has different underlying part colors except where the texture map applies a full color. 


</GridContainer>

### Preview skin tones



You must use **Blender 3.4+** to ensure that the helper shader configurations render correctly. If you are using a previous version of Blender, textures may not render as expected.



The Blender project file includes shader configurations that allow you to preview custom skin tones similar to how they appear in Studio. These custom colors do not export with the model, but can provide you a quick visual reference for how a custom skin color and texture might look in Roblox.

For this Blender shader configuration, keep in mind the following requirements:

- You must switch to **Viewport Shading** mode for textures to render as expected.
  [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Viewport-Shading-Setting.png)
- When swapping out textures, the normal map's colorspace reverts to **SRGB** instead of **NonColor**. If this occurs, you might need to change it back in order for the normal map to render correctly.

To preview your character's skin tone in Blender:

1. In **Layout**, select any geometry object, such as **Head_Geo**.
1. Navigate to the **Shading** tab, then in the node panel, set the **Shader Type** dropdown menu to **Object**.
1. Find the **PartColor** node that is attached to the **Mix** node, then pick a color and value on the node to apply a reference custom skin tone.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/basic-creation/Color_Picker_01.mp4)


### Export setup

While the skin tone preview is a critical element to verifying your templates color and tone compatibility in Roblox, it prevents your color texture map from automatically being packaged with the final `.fbx` file. There are two ways to resolve this before exporting your model:

- In the **Shading** tab, disconnect the **Mix** node and replace it with the **ColorMap** node.
- Export your textures manually as separate image files and add them later in Studio.

For instructions on how to perform either export workflow, see [Export textures](export-textures.md).

## Scene scale



You can skip this section if you are using a Blender downloadable template. The `.blend` versions of the templates already contain many of the project settings required when setting up a Blender project configuration.



When creating Roblox assets in a modeling application, it's important to ensure your `.fbx` exports scale correctly. During export, set **Transform** > **Apply Scalings** to **FBX Unit Scale**.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/skinned-meshes/Blender-Export-Settings-5.png)

If you run into scaling issues on import, see [Blender FBX scaling](../../blender.md#adjust-scale-fbx) for alternative approaches.

## Animation range



You can skip this section if you are using a Blender downloadable template. The `.blend` versions of the templates already contain many of the project settings required when setting up a Blender project configuration.



For custom characters with facial animation, ensure that the timeline range is set between 0 and 330:

1. In the top right of the Animation Panel, click and set **Start** to `0`.
2. In the top right of the Animation Panel, click and set **End** to `330`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/blender-ui/Timeline-Frames.png)



After you change your project settings, you can set these as your default Blender project settings by navigating to **File** > **Defaults** > **Save Startup File**.

Related: [Subject index](../../../../Indexes/art.md) · [Reference home](../../../../INDEX.md)
