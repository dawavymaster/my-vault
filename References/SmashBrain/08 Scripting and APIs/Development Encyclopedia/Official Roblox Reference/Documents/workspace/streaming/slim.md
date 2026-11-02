---
title: SLIM — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: workspace/streaming/slim.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/streaming/slim.md
license: CC-BY-4.0 prose; MIT code samples
---

# SLIM

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/workspace/streaming/slim.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

**SLIM** (Scalable Lightweight Interactive Models) is an automatic optimization system that generates lightweight, optimized representations of [Models](../../reference/engine/classes/Model.md) and platform avatars using cloud-based transcoding (converting assets into more efficient formats). When enabled, SLIM combines multiple parts into fewer draw calls (rendering commands sent to the GPU) and generates multiple levels of detail, allowing the engine to intelligently select the best representation based on distance, device capability, and available resources.

<GridContainer numColumns="2">
	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Disabled.jpg)
		
Without SLIM — streamed-out models are invisible

	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Enabled.jpg)
		
With SLIM — optimized stand-ins remain visible

	

</GridContainer>

SLIM provides three key benefits:

- <Chip label="Visual quality" size="small" variant="outlined" color="success" /> — Distant models appear more detailed than the legacy model level‑of‑detail system, maintaining closer fidelity to the original.
- <Chip label="Consistent transitions" size="small" variant="outlined" color="success" /> — All parts within a model switch detail levels simultaneously, eliminating jarring per-part transitions.
- <Chip label="Performance" size="small" variant="outlined" color="success" /> — Composite meshes dramatically reduce draw calls, triangle counts, and memory usage, enabling richer scenes across all device tiers.

Explore SLIM in these published games:

<GridContainer numColumns="2">
	

	  [![](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Demo-Models.png%29%5D%28https%3A/www.roblox.com/games/135885449743134/CPC-Slim-Template)
		
[**City People Cars SLIM Template**](https://www.roblox.com/games/135885449743134/CPC-Slim-Template) — World models with SLIM enabled

	

	

		[![](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Demo-Avatars.png%29%5D%28https%3A/www.roblox.com/games/81704282913046/SLIM-Platform-Avatars)
		
[**SLIM Platform Avatars**](https://www.roblox.com/games/81704282913046/SLIM-Platform-Avatars) — 200 animated avatars rendered with SLIM

	

</GridContainer>

## Prerequisites

SLIM requires the following:

1. [StreamingEnabled](../../reference/engine/classes/Workspace.md) must be enabled on the [Workspace](../../reference/engine/classes/Workspace.md) object. See also [streaming properties](techniques.md#streaming-properties) for related recommended settings.
2. The place must be **saved to Roblox** (not a local `.rbxl` file), as SLIM uses cloud transcoding to generate optimized assets. If you're testing locally, publish the place and then enable SLIM.
3. [Team Create](../../projects/collaboration.md) must be enabled for the game, as SLIM relies on associated properties for cloud asset generation.

## Technical behavior

When you publish or playtest a game with SLIM-enabled models, the engine uploads model data to a cloud service that generates optimized composite meshes with multiple levels of detail. At runtime, clients fetch these assets from the CDN and the engine selects the appropriate detail level based on distance and device capability, classifying each SLIM model into rendering zones based on distance from the camera:

[Upstream media: Diagram showing the four SLIM rendering zones, colored sky blue, teal, yellow, and vermilion, radiating from a player character.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Zones.jpg)

<table>
<thead>
	<tr>
		<th>Range</th>
		<th>Data Model State</th>
		<th>Rendering</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td><ColorSwatch value="rgb(86,180,233)" /></td>
		<td>Full instances streamed in.</td>
		<td>Traditional part-by-part rendering.</td>
	</tr>
	<tr>
		<td><ColorSwatch value="rgb(0,158,115)" /></td>
		<td>Full instances streamed in.</td>
		<td>The engine renders the SLIM composite when more efficient.</td>
	</tr>
	<tr>
		<td><ColorSwatch value="rgb(240,228,66)" /></td>
		<td>Instances streamed out. Only a minimal placeholder exists in the [DataModel](../../reference/engine/classes/DataModel.md), not the full model hierarchy.</td>
		<td>SLIM composite rendering.</td>
	</tr>
	<tr>
		<td><ColorSwatch value="rgb(213,94,0)" /></td>
		<td>Minimal placeholder in the [DataModel](../../reference/engine/classes/DataModel.md).</td>
		<td>Not rendered.</td>
	</tr>
</tbody>
</table>

## SLIM for models

SLIM works best on models that represent **static world geometry** — buildings, props, vehicles, terrain features, and other environment objects that don't change at/during runtime. Adding or removing parts, changing materials, or modifying geometry at runtime prevents SLIM from rendering the model correctly. See [model structure](techniques.md#model-structure) for general model structure guidance and [limitations](#limitations) for the full list of exclusions.

To enable SLIM on a model, set its [LevelOfDetail](../../reference/engine/classes/Model.md) property to [SLIM](../../reference/engine/enums/ModelLevelOfDetail.md) in the [Properties](../../studio/properties.md) window.

[Upstream media: The Properties window with the LevelOfDetail property set to SLIM.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Model-LevelOfDetail-SLIM.png)

When SLIM is set on a model, the engine:

1. Serializes the model's rendering-relevant properties (geometry, materials, textures, transforms) into a compact representation. Supported instance types within the model include [Part](../../reference/engine/classes/Part.md), [MeshPart](../../reference/engine/classes/MeshPart.md), [Decal](../../reference/engine/classes/Decal.md), [Texture](../../reference/engine/classes/Texture.md), [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md), [PartOperation](../../reference/engine/classes/PartOperation.md), [NegateOperation](../../reference/engine/classes/NegateOperation.md), and [SpecialMesh](../../reference/engine/classes/SpecialMesh.md).
2. Uploads this data to the cloud transcoding service on first publish or play.
3. The cloud service generates a composited mesh with multiple levels of detail, removing hidden internal geometry and optimizing textures.
4. At runtime, clients fetch the optimized SLIM asset and render it when the engine streams out the original model or when SLIM is more efficient than the full model.



Initial SLIM generation might take a few moments for complex models. The cloud service processes assets in the background, so if a model doesn't appear as SLIM immediately after enabling, wait 1–2 minutes and rejoin; the transcoded asset persists on the CDN and the client fetches it on the next session.



<BaseAccordion>


Converting from Streaming Mesh




If your game uses the legacy [StreamingMesh](../../reference/engine/enums/ModelLevelOfDetail.md) setting for [Model.LevelOfDetail](../../reference/engine/classes/Model.md), you can convert individual models by selecting them and changing the property in the [Properties](../../studio/properties.md) window, or you can batch-convert multiple models at once using a script like the following in the [Command&nbsp;Bar](../../studio/ui-overview.md#command-bar). Note that some models which worked with [StreamingMesh](../../reference/engine/enums/ModelLevelOfDetail.md) might need adjustments for SLIM, particularly those with overlapping parts or complex [PartOperation](../../reference/engine/classes/PartOperation.md) hierarchies.

```lua title="Batch-Convert StreamingMesh to SLIM"
for _, descendant in workspace:GetDescendants() do
    if descendant:IsA("Model") and descendant.LevelOfDetail ==
        Enum.ModelLevelOfDetail.StreamingMesh then
        descendant.LevelOfDetail = Enum.ModelLevelOfDetail.SLIM
    end
end
```



</BaseAccordion>

## SLIM for avatars

Platform avatars outside of the currently streamed area are not visible by default. Enabling SLIM avatars renders [standard](../../avatar/character-bodies/specifications.md) player characters&nbsp;— regardless of how many accessories or clothing layers they have&nbsp;— as lightweight, animated stand‑ins that maintain visual fidelity at a fraction of the rendering cost.





### Audience in Far Distance


<GridContainer numColumns="2">
	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Avatars-Enabled-Far.jpg)
		

		<AlertTitle>SLIM Enabled</AlertTitle>
		<Chip label="~170,000 triangles" size="medium" variant="outlined" color="success" style={{marginTop: '10px'}} />

		<Chip label="~4,000 client instances" size="medium" variant="outlined" color="success" style={{marginTop: '4px'}} />
		

	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Avatars-Disabled-Far.jpg)
		

		<AlertTitle>SLIM Disabled</AlertTitle>
		<Chip label="~2,600,000 triangles" size="medium" variant="outlined" color="error" style={{marginTop: '10px'}} />

		<Chip label="~60,000 client instances" size="medium" variant="outlined" color="error" style={{marginTop: '4px'}} />
		

	

</GridContainer>




### Audience in Near Proximity


<GridContainer numColumns="2">
	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Avatars-Enabled-Near.jpg)
		

		<AlertTitle>SLIM Enabled</AlertTitle>
		<Chip label="~100,000 triangles" size="medium" variant="outlined" color="success" style={{marginTop: '10px'}} />

		<Chip label="~31,000 client instances" size="medium" variant="outlined" color="success" style={{marginTop: '4px'}} />
		

	

	

		[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/streaming/SLIM-Avatars-Disabled-Near.jpg)
		

		<AlertTitle>SLIM Disabled</AlertTitle>
		<Chip label="~670,000 triangles" size="medium" variant="outlined" color="error" style={{marginTop: '10px'}} />

		<Chip label="~60,000 client instances" size="medium" variant="outlined" color="error" style={{marginTop: '4px'}} />
		

	

</GridContainer>






The key SLIM-specific property for avatars is [Workspace.EnableSLIMAvatars](../../reference/engine/classes/Workspace.md) which should be set to [Enabled](../../reference/engine/enums/RolloutState.md) in the **Properties** window, alongside [LevelOfDetail](../../reference/engine/classes/Model.md) set to [SLIM](../../reference/engine/enums/ModelLevelOfDetail.md) on your non‑avatar world models.

[Upstream media: The Properties window with the EnableSLIMAvatars property set to Enabled.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Workspace-EnableSLIMAvatars.png)

With [EnableSLIMAvatars](../../reference/engine/classes/Workspace.md) enabled, the engine:

- Renders a SLIM version when an actual avatar model streams out.
- Swaps between SLIM and full-resolution representations based on available resources, even inside the streaming radius.
- Throttles SLIM animations based on scene importance and available bandwidth.



<AlertTitle>Supported Avatars</AlertTitle>
<ul>
<li style={{marginBottom: '10px'}}>R15 avatars with a body, dynamic head, [standard](../../avatar/character-bodies/specifications.md#standard-r15-rigs) or [advanced](../../avatar/character-bodies/specifications.md#advanced-r15-rigs) R15 rig, and rigid/layered accessories.</li>
<li>Avatar changes made between the [CharacterAdded](../../reference/engine/classes/Player.md) event and [CharacterAppearanceLoaded](../../reference/engine/classes/Player.md) event.</li>
</ul>





	<AlertTitle>Excluded Avatars</AlertTitle>
	<ul>
	<li style={{marginBottom: '10px'}}>R6 avatars.</li>
	<li style={{marginBottom: '10px'}}>NPC characters (even those with a standard or advanced R15 rig).</li>
	<li style={{marginBottom: '10px'}}>Avatars with custom proportions, body scaling, or experience-applied avatar settings.</li>
	<li>Avatar changes made after the [CharacterAppearanceLoaded](../../reference/engine/classes/Player.md) event (equipping tools, accessory changes, [Highlight](../../reference/engine/classes/Highlight.md) additions, etc.).</li>
	</ul>



<BaseAccordion>


Testing SLIM Avatars




Unlike [model SLIM](#slim-for-models) which you can test alone by moving far from a model until it streams out, SLIM avatars require multiple players in the game to observe. Use one of these [testing modes](../../studio/testing-modes.md) to test SLIM avatars:

- [Team Test](../../studio/testing-modes.md#collaborative-testing) — Join with friends or alternate accounts to see SLIM avatars at distance.
- [Server and Clients](../../studio/testing-modes.md#multi-client-simulation) — Launch two or more client windows where each client displays avatar copies that the others render as SLIM when at distance.

Note that avatars must have been transcoded in a SLIM-enabled game before they appear as SLIM. If avatars don't render as SLIM in your first test, rejoin the game after a moment to allow transcoding to complete.


</BaseAccordion>

## Limitations

<table>
<thead>
	<tr>
		<th>Limitation</th>
		<th>Details</th>
	</tr>
</thead>
<tbody>
	<tr>
		<td>**Streaming required**</td>
		<td>SLIM only functions with [StreamingEnabled](../../reference/engine/classes/Workspace.md) set to `true`. Without streaming, SLIM‑eligible models fall back to traditional level‑of‑detail rendering.</td>
	</tr>
	<tr>
		<td>**Static models only**</td>
		<td>[Model SLIM](#slim-for-models) does not support models modified at runtime (parts added/removed, properties changed) or models that play animations.</td>
	</tr>
	<tr>
		<td>**Humanoid&nbsp;instances**</td>
		<td>The engine excludes models containing a [Humanoid](../../reference/engine/classes/Humanoid.md) from static [model SLIM](#slim-for-models) processing. Use [SLIM avatars](#slim-for-avatars) for animated player characters.</td>
	</tr>
	<tr>
		<td>**Avatar restrictions**</td>
		<td>[SLIM avatars](#slim-for-avatars) only support R15 player characters. R6 rigs, NPCs, and avatars with custom proportions fall back to default rendering.</td>
	</tr>
	<tr>
		<td>**Cloud dependency**</td>
		<td>The cloud service generates and stores SLIM assets on the CDN. Offline or local testing without a published place does not produce SLIM results.</td>
	</tr>
	<tr>
		<td>**Zero-scale models**</td>
		<td>The engine excludes models with a [Scale](../../reference/engine/classes/Model.md) of `0` from SLIM processing.</td>
	</tr>
	<tr>
		<td>**Platform&nbsp;availability**</td>
		<td>On platforms where SLIM is not yet supported, models set to [SLIM](../../reference/engine/enums/ModelLevelOfDetail.md) fall back to [Disabled](../../reference/engine/enums/ModelLevelOfDetail.md).</td>
	</tr>
</tbody>
</table>

## Debugging

To better understand the status of SLIM models, Roblox provides several **debug tint modes** in the **DebugVisualizations**&nbsp;⟩ **SlimTintMode** dropdown of the [Developer Console](../../studio/developer-console.md). Note that this menu is only available to creators who have **Edit** permissions for the game.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/debug-visualizations/SLIM-Tint-Mode-Menu.jpg)

There are multiple tint modes to select from. See [SlimTintMode](../../reference/engine/enums/SlimTintMode.md) for the color mappings of each mode.





### LOD


[LOD](../../reference/engine/enums/SlimTintMode.md) colors each mesh by its current level of detail using a blue-to-red heatmap. Blue indicates the lowest detail and warmer colors indicate higher detail.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/debug-visualizations/SLIM-Tint-Mode-LOD.mp4)






### Data Model State


[DataModelState](../../reference/engine/enums/SlimTintMode.md) colors meshes by streaming state of the [DataModel](../../reference/engine/classes/DataModel.md). Teal indicates the high-fidelity zone where the [DataModel](../../reference/engine/classes/DataModel.md) is present; yellow indicates the low-fidelity zone where the [DataModel](../../reference/engine/classes/DataModel.md) is absent.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/debug-visualizations/SLIM-Tint-Mode-DataModel.mp4)







You can also see SLIM debug visualizations in Studio by selecting a tint mode from the [Visualization&nbsp;Options](../../studio/ui-overview.md#visualization-options) menu:

[Upstream media: A close up view of the 3D viewport with the Visualization Options button indicated in the upper-right corner.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Visualization-Options.png)

In addition to the [LOD](https://create.roblox.com/docs/reference/engine/enums/SlimTintMode.md%29/reference/engine/enums/SlimTintMode) tint modes, Studio offers the [TranscoderStatus](../../reference/engine/enums/SlimTintMode.md) tint mode. While editing, only this tint mode is available in the visualization options menu; while playing, all the tint modes are available. See [SlimTranscoderStatus](../../reference/engine/enums/SlimTranscoderStatus.md) for the color mappings of each status.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/optimization/debug-visualizations/SLIM-Tint-Mode-Transcoder.mp4)


## Troubleshooting

<BaseAccordion>


SLIM model not appearing




- Verify that [StreamingEnabled](../../reference/engine/classes/Workspace.md) is `true`.
- Confirm the place is published to Roblox and [Team Create](../../projects/collaboration.md) is enabled.
- Check that [LevelOfDetail](../../reference/engine/classes/Model.md) is set to [SLIM](../../reference/engine/enums/ModelLevelOfDetail.md) for the model.
- Wait 1–2 minutes after first publish for cloud transcoding to complete, then rejoin.
- Ensure the model doesn't contain a [Humanoid](../../reference/engine/classes/Humanoid.md) instance.


</BaseAccordion>

<BaseAccordion>


Solid modeling operations not rendering correctly in SLIM




[PartOperation](../../reference/engine/classes/PartOperation.md) instances for [solid modeling](../../parts/solid-modeling.md) (unions, intersections, negations) might not render correctly in some SLIM models. If a union appears missing or distorted in the SLIM representation, try separating the affected [PartOperation](../../reference/engine/classes/PartOperation.md) into its own model or simplifying the CSG operation.


</BaseAccordion>

<BaseAccordion>


Z-fighting or flickering on SLIM models




Z-fighting can occur when parts in the original model have overlapping or coplanar faces. To resolve:

- Move overlapping parts slightly apart (even `0.01` studs is sufficient).
- Avoid perfectly flush surfaces between adjacent parts in the same model.



</BaseAccordion>

<BaseAccordion>


Texture or UV shifts on SLIM models




SLIM regenerates UV mappings (how textures are projected onto 3D surfaces) during transcoding. Default Roblox materials might show slightly different tiling patterns compared to the original. To mitigate:

- Use custom textures via [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md) for important surfaces.
- Group visually related parts into the same model to ensure consistent texturing.



</BaseAccordion>

<BaseAccordion>


SLIM avatars not rendering




- Verify [Workspace.EnableSLIMAvatars](../../reference/engine/classes/Workspace.md) is set to [Enabled](../../reference/engine/enums/RolloutState.md).
- Test with multiple clients using [Server and Clients](../../studio/testing-modes.md#multi-client-simulation) test mode (requires at least 2 clients).
- Ensure the avatar uses a [standard](../../avatar/character-bodies/specifications.md#standard-r15-rigs) or [advanced](../../avatar/character-bodies/specifications.md#advanced-r15-rigs) R15 rig without custom proportions.
- Confirm the game doesn't modify the avatar after the [Player.CharacterAppearanceLoaded](../../reference/engine/classes/Player.md) event.


</BaseAccordion>

<BaseAccordion>


Visual glitches on animated SLIM avatars




Full-body or finger animations might occasionally show visual artifacts due to bone replication timing. This is a known issue being actively improved. If the issue is severe, verify that animation scripts aren't modifying bone transforms outside of the standard animation pipeline.


</BaseAccordion>

<BaseAccordion>


Inaccurate triangle count in rendering stats




The rendering stats panel might report incorrect triangle counts when SLIM avatars are enabled. This is a known reporting bug and does not affect actual rendering performance.


</BaseAccordion>

Related: [Subject index](../../../Indexes/workspace.md) · [Reference home](../../../INDEX.md)
