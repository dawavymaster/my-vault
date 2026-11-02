---
title: 3D Export — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: art/modeling/gltf-export.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/gltf-export.md
license: CC-BY-4.0 prose; MIT code samples
---

# 3D Export

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/art/modeling/gltf-export.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

import BetaAlert from '../../includes/beta-features/beta-alert.md'

<BetaAlert betaName="glTF Export" leadIn="This feature is currently in beta. Enable it through " leadOut="." components={props.components} />

You can export your 3D Roblox assets as a **.glTF** ([GL Transmission Format](https://en.wikipedia.org/wiki/GlTF)) file format. This open standard format allows for efficient transfer of 3D assets and associated data between Studio and other software, such as Blender or Maya.



Some common use cases for .glTF export includes:

- Running [Avatar auto setup](../../avatar-setup/index.md#auto-setup), exporting the output and finalizing the meshes, cages, or rigging in a third-party tool.
- Exporting your entire place for high-fidelity scene renders in another 3D application.
- Creating 3D content in Studio, such as part-based models or editable meshes and making modifications in an external application.

Keep in mind that glTF supports specific 3D [components](#supported-components), has some [limitations](#limitations), and requires correct [permissions](#limitations) to export assets from Studio. Some of these specifications may change over the course of the beta.

## Supported components

glTF export supports the following types of 3D data:

- Meshes
- Textures
- Rigging and skinning data
- Vertex colors
- Cages
- Dynamic head FACS data.

## Limitations



See the beta announcement for the latest information on limitations and currently known bugs.



At this time, glTF has the following limitations:

- Does not support animation data.
- Inconsistent support for layered accessories — clothing accessories may not always position correctly and won't deform to avatar bodies outside of Roblox.

## Permissions



See the beta announcement for the latest information on permissions and upcoming changes.



You must have the correct permissions to export assets as .glTF. When exporting .glTF, Studio verifies that you have permissions to export that asset and may warn you if there are any conflicts.



You can export the following assets:

- Assets directly uploaded to your account
- Assets directly uploaded to one of your group accounts
- Mesh and image assets that have been explicitly shared with you or your group

You cannot export the following assets:

- Avatar Marketplace assets
- Acquired Creator Store assets
- Shared collaborator assets where the underlying meshes/images have not been explicitly shared
- Other `Open Use` (public) assets that have not been explicitly shared with you or your group

## How to use .glTF export

<BetaAlert betaName="glTF Export" leadIn="This feature is currently in beta. Enable it through " leadOut="." components={props.components} />

You can export selected items from the Explorer, or export the entire place.



To export from the Explorer:

1. Select the items you intend to export.
2. Right-click and navigate to **Save / Export** > **Export as glTF**.
3. Follow the prompts on screen to fine-tune your export components. Click **Export** when ready.
   1. After clicking Export, Studio runs a permission check. If there are any permission conflicts, a permission prompt appears with additional details.
4. In the file browser, select a location to save the .glTF file.

To export an entire place:

1. Navigate to **File** > **Export as glTF**.
2. Follow the prompts on screen to fine-tune your export components. Click **Export** when ready.
   1. After clicking Export, Studio runs a permission check. If there are any permission conflicts, a permission prompt appears with additional details.
3. In the file browser, select a location to save the .glTF file.

Related: [Subject index](../../../Indexes/art.md) · [Reference home](../../../INDEX.md)
