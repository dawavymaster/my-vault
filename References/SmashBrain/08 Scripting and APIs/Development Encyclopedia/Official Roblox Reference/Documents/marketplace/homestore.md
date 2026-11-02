---
title: UGC Homestore — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: marketplace/homestore.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/marketplace/homestore.md
license: CC-BY-4.0 prose; MIT code samples
---

# UGC Homestore

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/marketplace/homestore.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The **UGC Homestore** is a user-friendly template that avatar item creators can use to showcase and sell their marketplace items. This template is ideal for creators with an existing UGC catalog who want a dedicated space to promote their assets. Creators who sell their own avatar items from their own game also benefit from a [larger commission split](marketplace-fees-and-commissions.md#commissions).

The homestore template provides the following features that you can quickly customize with minimal scripting:

- **Mannequins** — 3D displays that can showcase avatar items. Users can interact with mannequins and purchase the showcased items.
- **Integrated shop** — Conveniently located shop button at the bottom of the screen opens a catalog where users can view and purchase items.
- **Modular Building Parts** — Customizable building components for creating a unique and personalized shopfront.

You can find the UGC Homestore Template in Roblox Studio's start screen. To access Studio's provided templates at any time, select **File** ⟩ **Open from Roblox** and select **Templates**.

## Customize Homestore

You can modify the features of the homestore to showcase and sell your assets as well as add your own distinct theme and design. If the place is unpublished, the homestore showcases Roblox-created assets on the mannequins and shop as reference.

### Mannequins

Each mannequin includes custom attributes that allow you to add avatar items, display different poses, use different skin tones, and more.

<GridContainer numColumns='2'>

[Upstream media: A store mannequin wearing a custom hair, sweater, skirt, and shoes](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/marketplace/Mannequin-Example.png)

When playtesting, the mannequin loads all the accessories and settings defined in its Attributes properties.




[Upstream media: The Properties window with the Attributes tab expanded - various components of the mannequin are added as property fields](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/marketplace/Mannequin-Explorer.png)

Custom Attributes properties allow you to edit accessories, body types, and other configurations.



</GridContainer> 


To customize a mannequin:

1. Select an existing mannequin object.
2. In **Properties Panel** ⟩ **Attributes**, modify the following fields:
   1. `accessoryIds` — Comma separated list of accessory IDs that display on mannequin.
   2. `bundleIds` — Comma separated list of bundle IDs that display on the mannequin.
      1. To add shoes, you must set them as a bundle to include the right and left shoe.
   3. `poseAnimation` — Animation ID for the mannequin, can be still or looped.
   4. `skinColor` — Sets color tone for the surface skin of the mannequin.



If scripting mannequin behavior, each mannequin includes the <code>Mannequin</code> tag for easy referencing.



### Shop

The template includes a shop button at the bottom of the screen visible for all users. When selected, a catalog interface opens displaying all available catalog items from the creator.

[Upstream media: Catalog interface with the default Roblox marketplace items](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/marketplace/Catalog-Example.png)


By default, the catalog applies the following behavior:

- If the place is unpublished, such as during initial playtesting, the catalog displays Roblox's marketplace items as reference.
- If the place is published, the catalog automatically displays the current game owner's available marketplace items.
  - If the current game owner doesn't have any available marketplace items, the catalog doesn't display any items.
  - You can [set a different creator's catalog](#specify-another-creators-catalog) as the default by modifying `ReplicatedStorage.Settings`.

#### Specify another creator's catalog

To set the catalog to use another creator's marketplace items:

1.  In the **Security** section of **File** ⟩ **Experience Settings**, enable **Allow Third Party Sales**.

    [Upstream media: Section of the Explorer window highlighting the Settings file in Replicated Storage.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/marketplace/Enable-Third-Party-Sales.png)

2.  Ensure that the marketplace items have their sale location set to `Marketplace and All Experiences` or have specified this specific game as a valid [sale location](publish-to-marketplace.md#sale-location).

    1.  If the game is added as a unique sale location, the game owner [must enable the specific asset for sale using the Creator Dashboard](../production/monetization/avatar-items.md#adding-items-to-experience).

        

        Failure to properly link and enable a third-party asset means that users can only see the added items, but can't purchase them.
        


3.  In **ReplicatedStorage**, open the **Settings** ModuleScript object.

    [Upstream media: Section of the Explorer window highlighting the Settings file in Replicated Storage.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/marketplace/ReplicatedStorage-Settings.png)

4.  Modify **DEFAULT_CREATOR_NAME** to the name of the creator.
    1.  If empty, the shop displays the entire Marketplace catalog from all creators.
5.  Set **FETCH_CREATOR_NAME** to `false`. This sets the catalog to always reference the **DEFAULT_CREATOR_NAME** instead of the game owner.

### Building

Each building component is designed to be modular and extendible. You can quickly duplicate pieces, rotate, and rearrange them to create larger and more intricate structures. For more information on working with modular environments, see [Assembling Modular Environments](../tutorials/use-case-tutorials/modeling/assemble-modular-environments.md).

### Advanced customizations

For an advanced technical breakdown of the template project, including descriptions of various scripts, components, and behaviors, navigate to `ServerScriptService` and open the `README` ModuleScript. This content is intended for creators who intend to modify the underlying scripts and behaviors of the template project.

[Upstream media: Section of the Explorer window highlighting the README file in ServerScriptService.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/publishing/marketplace/ServerScriptStorage-Readme.png)

Related: [Subject index](../../Indexes/marketplace.md) · [Reference home](../../INDEX.md)
