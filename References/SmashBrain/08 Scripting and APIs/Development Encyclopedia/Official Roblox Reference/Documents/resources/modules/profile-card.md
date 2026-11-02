---
title: Profile Card — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: resources/modules/profile-card.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/profile-card.md
license: CC-BY-4.0 prose; MIT code samples
---

# Profile Card

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/resources/modules/profile-card.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

It can be interesting to learn about other players. The **ProfileCard** [developer module](index.md) is a great way to see more information about others within a game, from badges achieved to the player's favorite games.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/profile-card/Showcase.mp4)


## Module usage

### Installation

To use the **ProfileCard** module in a game:

1. From Studio's **Window** menu or **Home** tab toolbar, open the [Toolbox](../../projects/assets/toolbox.md) and select the **Creator Store** tab.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Tab.png)

1. Make sure the **Models** sorting is selected, then click the **See&nbsp;All** button for **Categories**.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/toolbox/Creator-Store-Categories-See-All.png)

1. Locate and click the **Packages** tile.

1. Locate the **Profile Card** module and click it, or drag-and-drop it into the 3D view.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/profile-card/Toolbox-Icon.png)

1. In the [Explorer](../../studio/explorer.md) window, move the entire **ProfileCard** model into [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md). Upon running the game the module will begin running.

### Views

Profile cards have different views depending on whether you're viewing your own card or another player's card.





### Your Card


When you first spawn into the game, an icon appears over your character. Clicking the icon opens the profile card view. Once the card is closed, the icon disappears, but you can reopen the card at any time by clicking your character.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/profile-card/Player-Icon.jpg)

When viewing your own card, it appears as it would to another player, except placeholder text will appear for any blank inputs. Additionally, the status string is subject to **text filtering**, as any free text input should be.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/profile-card/Player-Card-Status-Empty.png)
    
Card without custom status

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/profile-card/Player-Card-Status-Set.png)
    
Card with custom status

  

</GridContainer>
<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/profile-card/Player-Card-Status-Entering.png)
    
Entering a custom status

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/profile-card/Player-Card-Status-Invalid.png)
    
Attempt to enter invalid status

  

</GridContainer>





### Other Player


Icons do not appear over other characters, but clicking on a character will open their profile card. The button in the upper-right corner of the card lets you quickly request that player as a friend.

Note that players under the age of 13 will only see the status message if it's appropriate for their age group.

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/profile-card/Other-Card-Status-Set.png)
    
Card with custom status

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/developer-modules/profile-card/Other-Card-Status-Empty.png)
    
Card without custom status

  

</GridContainer>






## API reference

### Functions

#### configure



configure(config: [table](https://create.roblox.com/docs/reference/engine/libraries/table.md%29)



Overrides default configuration options through the following keys/values in the `config` table. This function should be called from a [LocalScript](../../reference/engine/classes/LocalScript.md) within **StarterPlayerScripts**.

<table>
<thead>
	<tr>
		<th>Key</th>
		<th>Description</th>
		<th>Default</th>
    </tr>
</thead>
<tbody>
	<tr>
		<td>`alwaysOnTop`</td>
		<td>If `true`, shows locator icons on top of everything, preventing them from being blocked by 3D world objects.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`showPersonalIndicator`</td>
		<td>If `true`, shows the personal indicator when a player first joins the game.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`showBlur`</td>
		<td>If `true`, shows the blurry screen background when a player enters edit mode.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`maxClickDistance`</td>
		<td>Maximum distance from the camera viewpoint a card will appear when a character is clicked, measured in studs.</td>
		<td>100</td>
	</tr>
	<tr>
		<td>`backgroundColor`</td>
		<td>Background color for the card ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29).</td>
		<td>[228, 255, 255]</td>
	</tr>
	<tr>
		<td>`backgroundTransparency`</td>
		<td>Transparency of the card's `backgroundColor`.</td>
		<td>0.2</td>
	</tr>
	<tr>
		<td>`isScaled`</td>
		<td>If `true`, automatically scales the size of the text to fill the height of the space.</td>
		<td>false</td>
	</tr>
	<tr>
		<td>`isTruncated`</td>
		<td>If `true`, automatically hides the ends of strings that would otherwise be too long for proper viewing.</td>
		<td>true</td>
	</tr>
	<tr>
		<td>`hasRoundedCorners`</td>
		<td>If `true`, the card's corners will be rounded.</td>
		<td>false</td>
	</tr>
	<tr>
		<td>`cornerRadiusValue`</td>
		<td>Value of the [UICorner](../../reference/engine/classes/UICorner.md) corner radius, if `hasRoundedCorners` is `true`.</td>
		<td>20</td>
	</tr>
	<tr>
		<td>`hasBorder`</td>
		<td>If `true`, shows a border for the card.</td>
		<td>false</td>
	</tr>
	<tr>
		<td>`borderColor`</td>
		<td>Color of the card's border ([Color3](https://create.roblox.com/docs/reference/engine/datatypes/Color3.md%29). Only applies if `hasBorder` is `true`.</td>
		<td>[228, 255, 255]</td>
	</tr>
	<tr>
		<td>`borderThickness`</td>
		<td>Thickness of the card's border, if `hasBorder` is `true`.</td>
		<td>3</td>
	</tr>
	<tr>
		<td>`borderTransparency`</td>
		<td>Transparency of the card's border, if `hasBorder` is `true`.</td>
		<td>0</td>
	</tr>
	<tr>
		<td>`borderLineJoinMode`</td>
		<td>Corner style of the card's border ([LineJoinMode](https://create.roblox.com/docs/reference/engine/enums/LineJoinMode.md%29). Only applies if `hasBorder` is `true`.</td>
		<td>[Round](../../reference/engine/enums/LineJoinMode.md)</td>
	</tr>
	<tr>
		<td>`headerFontSize`</td>
		<td>Font size for the card's header.</td>
		<td>18</td>
	</tr>
	<tr>
		<td>`headerFontType`</td>
		<td>Font type for the card's header ([Font](https://create.roblox.com/docs/reference/engine/enums/Font.md%29).</td>
		<td>[GothamBlack](../../reference/engine/enums/Font.md)</td>
	</tr>
	<tr>
		<td>`textFontSize`</td>
		<td>Font size for the card's body text.</td>
		<td>15</td>
	</tr>
	<tr>
		<td>`textFontType`</td>
		<td>Font type for the card's body text ([Font](https://create.roblox.com/docs/reference/engine/enums/Font.md%29).</td>
		<td>[GothamMedium](../../reference/engine/enums/Font.md)</td>
	</tr>
</tbody>
</table>

```lua title="LocalScript" highlight="5-10"
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local ProfileCard = require(ReplicatedStorage.ProfileCard)

ProfileCard.configure({
	alwaysOnTop = true,
	maxClickDistance = 50,
	backgroundColor = Color3.fromRGB(0, 0, 0),
	backgroundTransparency = 0.4
})
```

Related: [Subject index](../../../Indexes/resources.md) · [Reference home](../../../INDEX.md)
