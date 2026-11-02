---
title: Custom thumbnails — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: marketplace/custom-thumbnails.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/marketplace/custom-thumbnails.md
license: CC-BY-4.0 prose; MIT code samples
---

# Custom thumbnails

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/marketplace/custom-thumbnails.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

Thumbnail images provide a preview of the 3D asset in the [Marketplace](https://www.roblox.com/catalog), user inventories, and avatar editors. Before [uploading an asset to the Marketplace](publish-to-marketplace.md), you can create your own thumbnails to customize the exact look and feel of your item preview thumbnails. This step is optional, but can help ensure that the thumbnail accurately portrays your item.

<GridContainer numColumns="3">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/marketplace/Thumbnail-Example-A.png)
    

      
The default thumbnail may not correctly represent your item.

    

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/marketplace/Thumbnail-Example-B.png)
    

      
A custom thumbnail can create a more accurate preview.

    

  

</GridContainer>

### Create thumbnails

You must create thumbnails before [publishing your asset on the Marketplace](publish-to-marketplace.md). You can quickly create these thumbnail configuration instances with the [Custom Thumbnail Tool](https://www.roblox.com/library/11628621048/UGC-Custom-Thumbnail-Tool). Roblox stores custom thumbnail information in a child `ThumbnailConfiguration` object that parents a `CameraTarget` and `CameraValue`.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/marketplace/Thumbnail-Configuration-Example.png)

To use the Custom Thumbnail Tool:

1. Install the [Custom Thumbnail Tool plugin](https://www.roblox.com/library/11628621048/UGC-Custom-Thumbnail-Tool). This may require restarting Studio.
2. In the **Explorer** window, select the [Accessory](../reference/engine/classes/Accessory.md) you intend to create a thumbnail for.
3. With the [Accessory](../reference/engine/classes/Accessory.md) highlighted in the **Explorer** window, navigate to the **Plugins** tab and click the **UGC Thumbnail Tool**. The viewport display updates and centers on the selected accessory in the workspace.
4. Adjust the viewport to center on your accessory. Use the following controls to help navigate the camera:

   - <kbd>W</kbd> <kbd>A</kbd> <kbd>S</kbd> <kbd>D</kbd> to pan the camera.
   - Hold **right-click** to rotate the camera.
   - Hold **middle-click** to pan the camera.
   - Hold <kbd>Shift</kbd> for fine adjustment.

5. When complete, click **Accept** to generate the thumbnail configuration objects.
6. You can preview the thumbnail by right-clicking the accessory in the **Explorer** window and selecting **Save To Roblox…**. The **Asset Configuration** window appears and displays the current thumbnail.

If your thumbnail does not look correct, **repeat steps 2-5** to overwrite the existing thumbnail data.



Once you upload an asset, you can't modify or change an asset's thumbnail.



### Troubleshooting thumbnails

If your thumbnails don't look the way you expect, you might need to manually resolve these issues or attempt to use the Custom Thumbnail tool again. See the following for common issues and fixes:

<table>
<thead>
  <tr>
    <th>Issue</th>
    <th>Description</th>
  </tr>
</thead>
<tbody>
  <tr>
    <td>Incorrect Thumbnail Zoom</td>
    <td>The scale of the thumbnail depends on the `Handle` size of the [Accessory](../reference/engine/classes/Accessory.md). For the best thumbnail, make sure your `Handle` covers the entire item. 

When changing the size of the `Handle` object, adjust the `Size` property instead of using the resize tool. The resize tool can cause other unintended changes to the item.

 You can resolve this issue by using the [Custom Thumbnail Tool](https://www.roblox.com/library/11628621048/UGC-Custom-Thumbnail-Tool).</td>
  </tr>
  <tr>
    <td>Backward Thumbnails</td>
    <td>When importing meshes, Studio may change the orientation of the custom model by 180°. To resolve this, you can rotate your mesh 180° in your third party modeling tool, such as Blender or Maya, and then re-import the 3D model into Studio. 

Regardless of import orientation, Studio equips the [Accessory](../reference/engine/classes/Accessory.md) on a character with the same fit and attachment.</td>
  </tr>
</tbody>
</table>

Related: [Subject index](../../Indexes/marketplace.md) · [Reference home](../../INDEX.md)
