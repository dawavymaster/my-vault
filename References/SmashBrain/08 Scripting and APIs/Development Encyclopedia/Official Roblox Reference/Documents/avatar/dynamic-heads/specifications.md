---
title: Dynamic head specifications — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/dynamic-heads/specifications.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/dynamic-heads/specifications.md
license: CC-BY-4.0 prose; MIT code samples
---

# Dynamic head specifications

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/dynamic-heads/specifications.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

Character body models with dynamic heads require a specific set of components and configuration standards so that the entire model works as expected across the platform, including universal support for head accessories and facial animation, and so that the characters can be sold on the Marketplace.

Before you start the export process, verify that your model meets the following modeling specifications and guidelines for proper Studio compatibility.



Validation for dynamic heads uses a specialized process that may require you to adjust your existing dynamic head asset. For more information, see [Dynamic head validation](validate.md).





[Avatar Setup](../../avatar-setup/index.md) automatically generates components for your avatar characters, **including the head cage and facial animation** required for the Marketplace. You can save time by submitting character models without avatar components into Avatar Setup, then modifying the output. If necessary, you can download your output as a `.gltf`, then adjust the FACS or cage data in your third-party modeling tool.

For issues or feedback regarding Avatar Setup, submit a [bug report](https://devforum.roblox.com/c/bug-reports/10).



## Outer cage

Like all avatar character [body parts](../character-bodies/specifications.md#body-parts), dynamic heads require an outer cage to ensure layered accessories work properly. In addition, dynamic head outer cages serve to establish **facial landmarks** for the eyes and mouth of the face for the validation process.

For information on how to improve or resolve errors with your dynamic head's outer cage, see [Dynamic head caging best practices](caging-best-practices.md).

### Facial landmarks

During validation, Roblox projects the cage eye/mouth regions to the base mesh to identify the eyes and mouth regions of your character head. Roblox expects the following 3 distinct landmarks in your cages:

- Left eye landmark
- Right eye landmark
- Mouth landmark

Even for non-humanoid faces that don't include visual eyes or mouths, it's important to ensure that these landmarks still exist and can be projected over your base mesh. For more information on this process, see [Dynamic head validation](validate.md).

<GridContainer numColumns ='3'>

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Cage-Landmark-A.png)


<center>Example face cage UV</center>






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Cage-Landmark-B.png)


<center>Highlighted vertices of cage are used to track eyes/mouth on base mesh</center>






[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Cage-Landmark-C.png)


<center>Landmarks from cage applied to base mesh, used as an indicator for basic animation support during validation</center>



</GridContainer>



The mouth landmark vertices are on the **second loop** of vertices from the mouth opening. This precision can help prevent issues with [landmark validation](validate.md#landmark-projection).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/art/avatar/Mouth-Vertices-Warning.png)



## FACS poses

Dynamic heads support facial animation and can include many different base poses to meet the needs of your character design. That being said, avatar character bodies require at least the following 17 [FACS poses](facs-poses-reference.md) to support avatar chat:

- `LeftEyeClosed`
- `RightEyeClosed`
- `EyesLookDown`
- `JawDrop`
- `Pucker`
- `LeftLipCornerPuller`
- `RightLipCornerPuller`
- `ChinRaiser`
- `ChinRaiserUpperLip`
- `LeftCheekRaiser`
- `RightCheekRaiser`
- `LeftInnerBrowRaiser`
- `RightInnerBrowRaiser`
- `LeftLipCornerDown`
- `RightLipCornerDown`
- `LeftLowerLipDepressor`
- `RightLowerLipDepressor`



While these 17 poses are a requirement, it's recommended to include as many facial poses as possible in your asset to improve expressiveness and facial animation fidelity for facial animations.



To pass the dynamic head [validation process](validate.md), your character's head must successfully perform the following 5 facial actions. If the dynamic head can't deform at the points of the cage's [facial landmarks](#facial-landmarks) for these actions, validation fails for the asset.

<table>
<thead>
  <tr>
    <th>Action Unit Test</th>
    <th>Non-Zero Control Values</th>
  </tr></thead>
<tbody>
  <tr>
    <td>Left eye blink</td>
    <td>`LeftEyeClosed` = `1`
`EyesLookDown` = `1`</td>
  </tr>
  <tr>
    <td>Right eye blink</td>
    <td>`RightEyeClosed` = `1`
`EyesLookDown` = `1`</td>
  </tr>
  <tr>
    <td>Mouth opens</td>
    <td>`JawDrop` = `1`</td>
  </tr>
  <tr>
    <td>Happy expression </td>
    <td>`Pucker` = `1`
`LeftLipCornerPuller` = `1`
`RightLipCornerPuller` = `1`</td>
  </tr>
  <tr>
    <td>Sad expression</td>
    <td>`ChinRaiser` = `1`
`ChinRaiserUpperLip` = `1`
`LeftCheekRaiser` = `0.85`
`RightCheekRaiser` = `0.85`
`LeftInnerBrowRaiser` = `1`
`RightInnerBrowRaiser` = `1`
`LeftLipCornerDown` = `1`
`RightLipCornerDown` = `1`
`LeftLowerLipDepressor` = `1`
`RightLowerLipDepressor` = `1`</td>
  </tr>
</tbody>
</table>

## Marketplace requirements

Along with the other technical requirements listed, your character bodies with dynamic heads must meet the following additional specifications before uploading them to the Marketplace to sell:

- Ensure that your character bodies adhere to [Marketplace policies](../../marketplace/marketplace-policy.md).
- Whenever applicable, ensure that your character bodies adhere to Roblox's [custom mesh specifications](../../art/modeling/specifications.md) and [character body specifications](../character-bodies/specifications.md).
- Object [Material](../../reference/engine/classes/MeshPart.md) is set to `Plastic`.
- Object [Transparency](../../reference/engine/classes/MeshPart.md) is set to `0`.
- Object [VertexColor](../../reference/engine/classes/MeshPart.md) is the default `1, 1, 1`.
- If your character's head includes separate eyelash and eyebrow assets, you must add them to your character body model as [Accessory](../../reference/engine/classes/Accessory.md) objects. For more information, see [Publish bodies with eyelashes and eyebrows](../../art/accessories/publish-eyebrows-eyelashes.md).
- Your [Model](../../reference/engine/classes/Model.md) instance doesn't contain extraneous objects, like [Script](../../reference/engine/classes/Script.md) or additional [Part](../../reference/engine/classes/Part.md) instances.

Related: [Subject index](../../../Indexes/avatar.md) · [Reference home](../../../INDEX.md)
