---
title: include — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: includes/studio/character-controller.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/studio/character-controller.md
license: CC-BY-4.0 prose; MIT code samples
---

# include

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/includes/studio/character-controller.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The CCL is **opt-in** through Studio's [Avatar Settings](../../studio/avatar-settings.md) window. To enable it:

1. Enable the CCL beta through **File** ⟩ **Beta Features** ⟩ **AvatarAbilities Character Controller Library**.
1. From the **Avatar** tab, open [Avatar Settings](../../studio/avatar-settings.md).

   [Upstream media: Avatar Settings indicated in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Avatar-Settings.png)

1. Select the **Movement** tab on the left side of the window and, in the **Abilities** section, select **Character&nbsp;Controller&nbsp;Library**.

   [Upstream media: Character Controller Library toggle in the Avatar Settings window](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Avatar-Settings-CCL.png)

1. All of the standard abilities like **Running**, **Jumping**, and **Climbing** are enabled by default. To disable any of them at runtime, uncheck the associated box.

   

	 It's not recommended to disable **Running**, as doing so will prevent characters from moving along the ground. Additionally, you should always keep **Getting&nbsp;Up** enabled if **Falling&nbsp;Down** is enabled, as a mismatch will allow characters to fall down (trip) but never get back up.

Related: [Subject index](../../../Indexes/includes.md) · [Reference home](../../../INDEX.md)
