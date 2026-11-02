---
title: Style Editor — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: ui/styling/editor.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/styling/editor.md
license: CC-BY-4.0 prose; MIT code samples
---

# Style Editor

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/ui/styling/editor.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

import BetaAlert from '../../includes/beta-features/beta-alert.md'

The built-in **Style Editor** is a comprehensive tool that allows you to create, manage, and apply UI styles for Roblox games through a combination of [tokens](#style-tokens), [design sheets](#design-sheets), [style rules](#style-rules), and [themes](#style-themes).









Access the **Style Editor** via the **UI** tab.

[Upstream media: Style Editor tool indicated in UI tab of Studio toolbar](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Style-Editor.png)

Once open, click the **Create Design** button to generate a base style set.

[Upstream media: Create Design button in opening dialog of Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Create-Design-Entry.png)



Creating a design style set through the Style Editor generates a **BaseStyleSheet** inside a **Design** folder within [ReplicatedStorage](../../reference/engine/classes/ReplicatedStorage.md). This base sheet syncs specific engine‑level defaults like the [Color3](../../reference/engine/datatypes/Color3.md) default of 
`[163, 162, 165]`
 with defaults that come from insertion workflows in Studio. It's highly recommended that you do **not** delete or attempt to modify the base style sheet&nbsp;— instead, build tokens and style rules around a design sheet to match your UI goals.

Additionally, a **StyleSheet** sheet is generated in the **Design** folder which contains a [StyleDerive](../../reference/engine/classes/StyleDerive.md) to the base style sheet. If you choose to remove that [StyleDerive](../../reference/engine/classes/StyleDerive.md), unstyled values for [GuiObjects](../../reference/engine/classes/GuiObject.md) may become unexpected values, for example a default [Size](../../reference/engine/classes/GuiObject.md) of 
`0, 0, 0, 0`
.



## Style tokens

Style **tokens**, defined through [attributes](../../studio/properties.md#instance-attributes) of a token [StyleSheet](../../reference/engine/classes/StyleSheet.md), represent UI property variables that can be used across styles and components; for example, there could be a common color for a [Frame.BackgroundColor3](../../reference/engine/classes/Frame.md), [TextLabel.TextColor3](../../reference/engine/classes/TextLabel.md), and [UIStroke.Color](../../reference/engine/classes/UIStroke.md). Tokens are comparable to [CSS variables](css-comparisons.md#variables).



Although not required for UI styling, tokens are highly recommended for extensible UI design and style updates over time. You should begin by creating the following tokens to understand how they tie into other aspects of universal styling.



1. Create a new token style sheet:

   1. In the left column of the Style Editor, hover over **Tokens**, click the **&CirclePlus;**, and select **New&nbsp;Token&nbsp;StyleSheet**.
   2. Rename the new sheet to `TokenSheet`.

   [Upstream media: New token sheet created in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-TokenSheet-New.png)

2. With the new token sheet selected, create several tokens by clicking **Add&nbsp;a&nbsp;Token…** in the main panel. These tokens will be used throughout this guide for both [rules](#style-rules) and [themes](#style-themes).

   [Upstream media: Token addition field in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-TokenSheet-Add-Token.png)

   <table size="small">
	 <thead>
	   <tr>
	   <th>Token Name</th>
	   <th>Type</th>
	   <th>Value</th>
	   </tr>
   </thead>
	 <tbody>
	   <tr>
       <td>`Gold`</td>
       <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
       <td>`#ffcc00`</td>
     </tr>
	   <tr>
       <td>`Magenta`</td>
       <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
       <td>`#ff0099`</td>
     </tr>
	   <tr>
       <td>`Orange`</td>
       <td>[Color3](../../reference/engine/datatypes/Color3.md)</td>
       <td>`#dd6030`</td>
     </tr>
	   <tr>
       <td>`Oswald`</td>
       <td>[Font](../../reference/engine/datatypes/Font.md)</td>
       <td>`Oswald`</td>
     </tr>
     <tr>
       <td>`Rad20`</td>
       <td>[UDim](../../reference/engine/datatypes/UDim.md)</td>
       <td>`0, 20`</td>
     </tr>
     <tr>
       <td>`RectL`</td>
       <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
       <td>
`0, 300, 0, 160`
</td>
     </tr>
     <tr>
       <td>`SquareL`</td>
       <td>[UDim2](../../reference/engine/datatypes/UDim2.md)</td>
       <td>`0, 200, 0, 200`</td>
     </tr>
     <tr>
       <td>`Text24`</td>
       <td>number</td>
       <td>`24`</td>
     </tr>
     <tr>
       <td>`Text32`</td>
       <td>number</td>
       <td>`32`</td>
     </tr>
   </tbody>
   </table>

   [Upstream media: Tokens added to TokenSheet in Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-TokenSheet-Tokens.png)

## Design sheets

A design style sheet aggregates [style rules](#style-rules) and can be linked to [DataModel](../../reference/engine/classes/DataModel.md) trees to apply style properties to UI instances. Only one [StyleSheet](../../reference/engine/classes/StyleSheet.md) can apply to a given tree, although you can use [themes](#style-themes) to swap related styles across your UI, a concept covered later in this guide.

A prepopulated design sheet named **StyleSheet** is created via the **Create&nbsp;Design** button. It contains class rules for common UI objects such as [Frame](../../reference/engine/classes/Frame.md) and [TextLabel](../../reference/engine/classes/TextLabel.md). It also contains two [StyleDerive](../../reference/engine/classes/StyleDerive.md) instances which derive (inherit) [tokens](#style-tokens) and styles from the base style sheet for use in your custom styling configurations.

[Upstream media: Initial configuration of design sheet in Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Initial-Config.png)

Once you have a design sheet, you can set up a test [on‑screen container](../on-screen-containers.md) to use with the Style Editor, or an [in‑game container](../in-experience-containers.md) if desired.

1. Hover over [StarterGui](../../reference/engine/classes/StarterGui.md) in the [Explorer](../../studio/explorer.md) and insert a [ScreenGui](../../reference/engine/classes/ScreenGui.md).
2. Confirm that a new [StyleLink](../../reference/engine/classes/StyleLink.md) instance appears under the [ScreenGui](../../reference/engine/classes/ScreenGui.md) with its [StyleSheet](../../reference/engine/classes/StyleLink.md) property set to the **StyleSheet** design sheet.

   

   

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/explorer/StarterGui-ScreenGui-StyleLink.png)
   

   

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/StyleLink-StyleSheet.png)
   

   


   

   If the [StyleLink](../../reference/engine/classes/StyleLink.md) is not created, you can quickly create one by selecting the [ScreenGui](../../reference/engine/classes/ScreenGui.md) in the [Explorer](../../studio/explorer.md) as well as the **StyleSheet** design sheet in the left column of the Style Editor. Then, click the **Insert&nbsp;StyleLink** button in the upper‑right section of the editor's main panel.
	 


## Style rules

Style **rules** apply to every instance that matches the rule's [Selector](../../reference/engine/classes/StyleRule.md) definition to match characteristics such as class name, instance tag, and hierarchy relationships. At a high level, instance matching and modification via a rule's [Selector](../../reference/engine/classes/StyleRule.md) definition operates through:

- Roblox [class](#class-rule) selectors which target all instances of a given UI class, for example [Frame](../../reference/engine/classes/Frame.md), [ImageLabel](../../reference/engine/classes/ImageLabel.md), [TextButton](../../reference/engine/classes/TextButton.md), etc.
- Instance [tag](#tag-rule) selectors that target specific UI objects [tagged](../../studio/properties.md#instance-tags) through [CollectionService](../../reference/engine/classes/CollectionService.md).
- Instance [modifiers](#ui-modifier) applied through phantom [UIComponents](../../reference/engine/classes/UIComponent.md) such as [UICorner](../../reference/engine/classes/UICorner.md) or [UIStroke](../../reference/engine/classes/UIStroke.md).
- [GuiObject](../../reference/engine/classes/GuiObject.md) [state](#state-rule) selectors which correspond to one of the four [GuiState](../../reference/engine/enums/GuiState.md) enum values such as [Hover](../../reference/engine/enums/GuiState.md).
- Instance name selection according to the value of the UI object's [Instance.Name](../../reference/engine/classes/Instance.md).

### Class rule

A style **class** selector targets all instances of a given UI class. The following rule setup styles all [Frames](../../reference/engine/classes/Frame.md) with a uniform background color and size.

1. In the left column of the Style Editor, select **Frame** in the **UI&nbsp;Elements** branch.

   [Upstream media: Default class style in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Class-Rule-New-Class.png)

2. Link two previously created [style tokens](#style-tokens) to two [Frame](../../reference/engine/classes/Frame.md) properties:

   <table size="small">
	 <thead>
	   <tr>
	   <th>Property</th>
	   <th>Style Token</th>
	   </tr>
   </thead>
	 <tbody>
	   <tr>
       <td>[BackgroundColor3](../../reference/engine/classes/Frame.md)</td>
       <td>`$Magenta`</td>
     </tr>
     <tr>
       <td>[Size](../../reference/engine/classes/Frame.md)</td>
       <td>`$SquareL`</td>
     </tr>
   </tbody>
   </table>

   1. Click **Add a Property…** in the main panel and select the necessary property. Note that you can type keywords to more quickly find properties in the dropdown menu.
   2. Instead of entering a static value, click the **⋮** button and select **Link&nbsp;Token**.
   3. Click the `$` which appears in the value field and select the proper associated token.

	 

	 [Upstream media: Token linking workflow diagrammed in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Class-Rule-Configure.png)
	 


	 [Upstream media: Class rule configured with tokens in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Class-Rule-Tokens.png)

3. Insert a new [Frame](../../reference/engine/classes/Frame.md) into the [ScreenGui](../../reference/engine/classes/ScreenGui.md) you previously [created and linked](#design-sheets). The styles you defined should automatically apply to it.

   [Upstream media: Final styled class rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Class-Rule-Result.png)

### Tag rule

Instance **tag** selectors target specific UI objects [tagged](../../studio/properties.md#instance-tags) through [CollectionService](../../reference/engine/classes/CollectionService.md). The following rule setup styles a [TextButton](../../reference/engine/classes/TextButton.md) tagged as `ButtonPrimary` with a custom background color, font, and text size.

1. In the left column of the Style Editor, hover over the **StyleSheet** sheet, click the **⋮** button, and navigate through to **New**&nbsp;⟩ **Tag**.

   [Upstream media: Creation of tag rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Tag-Rule-New.png)

2. Rename the new tag rule `.ButtonPrimary` (note the leading `.`).

   [Upstream media: Tag rule renamed in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Tag-Rule-Renamed.png)

3. Link three previously created [style tokens](#style-tokens) to three [TextButton](../../reference/engine/classes/TextButton.md) properties:

   <table size="small">
	 <thead>
	   <tr>
	   <th>Property</th>
	   <th>Style Token</th>
	   </tr>
   </thead>
	 <tbody>
	   <tr>
       <td>[BackgroundColor3](../../reference/engine/classes/TextButton.md)</td>
       <td>`$Gold`</td>
     </tr>
     <tr>
       <td>[FontFace](../../reference/engine/classes/TextButton.md)</td>
       <td>`$Oswald`</td>
     </tr>
     <tr>
       <td>[TextSize](../../reference/engine/classes/TextButton.md)</td>
       <td>`$Text32`</td>
     </tr>
   </tbody>
   </table>

   1. Click **Add a Property…** in the main panel and select the necessary property. Remember that you can type keywords to more quickly find properties in the dropdown menu.
   2. Instead of entering a static value, click the **⋮** button and select **Link&nbsp;Token**.
   3. Click the `$` which appears in the value field and select the proper associated token.

   

	 [Upstream media: Token linking workflow diagrammed in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Tag-Rule-Configure.png)
	 


	 [Upstream media: Tag rule configured with tokens in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Tag-Rule-Tokens.png)

4. Insert a new [TextButton](../../reference/engine/classes/TextButton.md) into the [ScreenGui](../../reference/engine/classes/ScreenGui.md) you previously [created and linked](#design-sheets) and [tag](../../studio/properties.md#instance-tags) it as `ButtonPrimary`. A convenient shortcut is as follows:

   1. Make sure the new [TextButton](../../reference/engine/classes/TextButton.md) is selected in the [Explorer](../../studio/explorer.md).
   2. With the **.ButtonPrimary** tag rule selected in the left column of the Style Editor, click **Apply&nbsp;Tag** in the main panel. The styles you defined should automatically apply to the button.

   

	 [Upstream media: Tag linking workflow diagrammed in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Tag-Rule-Apply-Tag.png)
	 


	 [Upstream media: Final styled tag rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Tag-Rule-Result.png)

### UI modifier

Instance modifier selectors apply phantom [UIComponents](../../reference/engine/classes/UIComponent.md) such as [UICorner](../../reference/engine/classes/UICorner.md) or [UIStroke](../../reference/engine/classes/UIStroke.md) to further style an object. The following rule setup styles a [TextLabel](../../reference/engine/classes/TextLabel.md) with a custom text size and rounded corners.

1. In the left column of the Style Editor, select **TextLabel** in the **UI&nbsp;Elements** branch.

   [Upstream media: Default class style in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Modifier-Rule-New-Class.png)

2. Link a previously created [style token](#style-tokens) to the [TextSize](../../reference/engine/classes/TextLabel.md) property:

   1. Click **Add a Property…** in the main panel and select the [TextSize](../../reference/engine/classes/TextLabel.md) property. Remember that you can type keywords to more quickly find properties in the dropdown menu.
   2. Instead of entering a static value, click the **⋮** button and select **Link&nbsp;Token**.
   3. Click the `$` which appears in the value field and select the `$Text32` token.

   

	 [Upstream media: Token linking workflow diagrammed in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Modifier-Rule-Configure.png)
	 


	 [Upstream media: Class rule configured with tokens in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Modifier-Rule-Tokens.png)

A **pseudo instance** is required to configure and apply rounded corners to other elements. To create one:

1. In the left column, hover over **TextLabel**, click the **⋮** button, and navigate through to **New**&nbsp;⟩ **Pseudo&nbsp;Instance**&nbsp;⟩ **UICorner**.

   [Upstream media: Creation of a pseudo instance in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Modifier-Rule-Pseudo-Instance-New.png)

   A new **UICorner** pseudo instance appears under the **TextLabel** element in the left column.

	 [Upstream media: Resulting pseudo instance in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Modifier-Rule-Pseudo-Instance-Created.png)

2. With the new **UICorner** instance selected in the left column, link a previously created [style token](#style-tokens) to the [CornerRadius](../../reference/engine/classes/UICorner.md) property:

   1. Click **Add a Property…** in the main panel and select the [CornerRadius](../../reference/engine/classes/UICorner.md) property.
   2. Instead of entering a static value, click the **⋮** button and select **Link&nbsp;Token**.
   3. Click the `$` which appears in the value field and select the `$Rad20` token.

	 [Upstream media: Pseudo instance configured with tokens in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Modifier-Rule-Pseudo-Instance-Tokens.png)

3. Insert a new [TextLabel](../../reference/engine/classes/TextLabel.md) into the [ScreenGui](../../reference/engine/classes/ScreenGui.md) you previously [created and linked](#design-sheets). The styles you defined should automatically apply to it.

   [Upstream media: Final styled modifier rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Modifier-Rule-Result.png)

### State rule

[GuiObject](../../reference/engine/classes/GuiObject.md) **state** selectors correspond to one of the four [GuiState](../../reference/engine/enums/GuiState.md) enum values such as [Hover](../../reference/engine/enums/GuiState.md), letting you automatically configure style changes for interactive states. The following rule setup creates a hover state of `-4` degrees rotation for all [ImageButtons](../../reference/engine/classes/ImageButton.md).

1. In the left column of the Style Editor, select **ImageButton** in the **UI&nbsp;Elements** branch.

   [Upstream media: Default class style in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-State-Rule-New-Class.png)

2. Click the **⋮** button and navigate through to **New**&nbsp;⟩ **GuiState**&nbsp;⟩ **Hover**.

   [Upstream media: Creation of state rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-State-Rule-New.png)

	 A new **Hover** state modifier instance appears under the **ImageButton** element in the left column.

	 [Upstream media: Resulting state rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-State-Rule-Created.png)

3. With the new **Hover** modifier selected in the left column, click **Add&nbsp;a&nbsp;Property…** in the main panel and select [Rotation](../../reference/engine/classes/ImageButton.md). Remember that you can type keywords to more quickly find properties in the dropdown menu.
4. Enter `-4` in the property's value field.

   [Upstream media: State rule configured with tokens in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-State-Rule-Tokens.png)

5. Insert a new [ImageButton](../../reference/engine/classes/ImageButton.md) into the [ScreenGui](../../reference/engine/classes/ScreenGui.md) you previously [created and linked](#design-sheets). When you hover over the button in the viewport, it should rotate 4 degrees counterclockwise.

   [Upstream media: Final styled state rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-State-Rule-Result.png)

## Style queries

Style **queries**, similar to [CSS container and media queries](css-comparisons.md#queries), allow you to apply conditional logic to your UI based on container size, input type, or other factors. The Style Editor provides a streamlined workflow to create both the query logic (conditions) and the resulting styles as a unified set.

### Built-in queries

Some [StyleQuery](../../reference/engine/classes/StyleQuery.md) conditions are very common, such as changing properties based on the [ViewportDisplaySize](../../reference/engine/classes/GuiService.md). To simplify this, the Style Editor includes **built‑in** queries which allow you to create conditional rules without needing a pseudo or real instance of a [StyleQuery](../../reference/engine/classes/StyleQuery.md); instead, you simply use a query rule with a predefined selector like `ViewportDisplaySizeSmall`.

The following steps demonstrate how to generate built‑in queries for a [TextLabel](../../reference/engine/classes/TextLabel.md) to handle [Small](../../reference/engine/enums/DisplaySize.md), [Medium](../../reference/engine/enums/DisplaySize.md), and [Large](../../reference/engine/enums/DisplaySize.md) viewport sizes.

1. In the left column of the Style Editor, hover over **TextLabel**, click the **⋮** button, and navigate through to **New**&nbsp;⟩ **StyleQuery**&nbsp;⟩ **Builtin**&nbsp;⟩ **ViewportDisplaySize**.

   [Upstream media: Creation of a built-in StyleQuery in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Query-New-Builtin.png)

   This creates a **Queries** folder under the **TextLabel** rule containing three query rules:

   - **@ViewportDisplaySizeLarge** — Define properties that apply when the viewport is [Large](../../reference/engine/enums/DisplaySize.md).
   - **@ViewportDisplaySizeMedium** — Define properties that apply when the viewport is [Medium](../../reference/engine/enums/DisplaySize.md).
   - **@ViewportDisplaySizeSmall** — Define properties that apply when the viewport is [Small](../../reference/engine/enums/DisplaySize.md).

   [Upstream media: Hierarchy of a StyleQuery within a class rule.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Query-Builtin-Hierarchy.png)

2. Click **Add a Property…** under each query rule and set the specific [Text](../../reference/engine/classes/TextLabel.md) string that should display when that query is active:

   <table size="small">
   <thead>
     <tr>
       <th>Query Rule</th>
       <th>Property</th>
       <th>Value</th>
     </tr>
   </thead>
   <tbody>
     <tr>
       <td>**@ViewportDisplaySizeLarge**</td>
       <td>[Text](../../reference/engine/classes/TextLabel.md)</td>
       <td>`Large Text`</td>
     </tr>
     <tr>
       <td>**@ViewportDisplaySizeMedium**</td>
       <td>[Text](../../reference/engine/classes/TextLabel.md)</td>
       <td>`Medium Text`</td>
     </tr>
     <tr>
       <td>**@ViewportDisplaySizeSmall**</td>
       <td>[Text](../../reference/engine/classes/TextLabel.md)</td>
       <td>`Small Text`</td>
     </tr>
   </tbody>
   </table>

3. To verify the queries, use the [Device Emulator](../../studio/testing-modes.md#device-emulation) to test how the UI responds to different resolutions across three distinct devices:

   1. Insert a new [TextLabel](../../reference/engine/classes/TextLabel.md) into the [ScreenGui](../../reference/engine/classes/ScreenGui.md).
   2. Change the **Device** in the [Device Emulator](../../studio/testing-modes.md#device-emulation) to see the text change in real time.

      <table size="small">
      <thead>
      <tr>
       <th>Size</th>
       <th>Example Emulations</th>
      </tr>
      </thead>
      <tbody>
      <tr>
       <td>[Large](../../reference/engine/enums/DisplaySize.md)</td>
       <td>**PS5**, **PS4**, **Xbox One**</td>
      </tr>
      <tr>
       <td>[Medium](../../reference/engine/enums/DisplaySize.md)</td>
       <td>**Average Laptop**, **HD 720**</td>
      </tr>
      <tr>
       <td>[Small](../../reference/engine/enums/DisplaySize.md)</td>
       <td>**iPhone XR**, **iPad 7th Generation**</td>
      </tr>
      </tbody>
      </table>

### Custom query

You can add a style query to any existing rule to create responsive UI that adapts to its container. The following setup configures a [TextLabel](../../reference/engine/classes/TextLabel.md) to automatically change its appearance only when it expands to a width of 400 pixels or more.

1. In the left column of the Style Editor, hover over **TextLabel**, click the **⋮** button, and navigate through to **New**&nbsp;⟩ **StyleQuery**&nbsp;⟩ **Custom**.

   [Upstream media: Creation of a custom StyleQuery in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Query-New-Custom.png)

   This action creates a **Queries** folder under the **TextLabel** rule containing two linked items:

   - **::StyleQuery** pseudo-instance rule where you define the **Conditions**.
   - **@StyleQuery** rule where you define the **Properties** to apply when those conditions are met.

   [Upstream media: Hierarchy of a StyleQuery within a class rule.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Query-Custom-Hierarchy.png)

2. Select the parent **TextLabel** rule in the main panel and define the following default properties:

   <table size="small">
   <thead>
     <tr>
     <th>Property</th>
     <th>Value</th>
     </tr>
   </thead>
   <tbody>
     <tr>
       <td>[BackgroundColor3](../../reference/engine/classes/TextLabel.md)</td>
       <td>`$Magenta`</td>
     </tr>
     <tr>
       <td>[Text](../../reference/engine/classes/TextLabel.md)</td>
       <td>`Default Text`</td>
     </tr>
   </tbody>
   </table>

3. Select the **::StyleQuery** rule in the main panel, click **Add&nbsp;a&nbsp;Condition…**, and configure the following:

   <table size="small">
   <thead>
     <tr>
     <th>Condition</th>
     <th>Value</th>
     </tr>
   </thead>
   <tbody>
     <tr>
       <td>`MinSize`</td>
       <td>`400, 0`</td>
     </tr>
   </tbody>
   </table>

	 

	 See [StyleQuery.IsActive](../../reference/engine/classes/StyleQuery.md) as a reference for other conditions available through the **::StyleQuery** rule.
	 


4. Select the **@StyleQuery** rule in the main panel and set the properties that should apply when the query is active:

   <table size="small">
   <thead>
     <tr>
     <th>Property</th>
     <th>Value</th>
     </tr>
   </thead>
   <tbody>
     <tr>
       <td>[BackgroundColor3](../../reference/engine/classes/TextLabel.md)</td>
       <td>`$Gold`</td>
     </tr>
     <tr>
       <td>[Text](../../reference/engine/classes/TextLabel.md)</td>
       <td>`Large Text`</td>
     </tr>
   </tbody>
   </table>

To verify the query, you can manually resize a [TextLabel](../../reference/engine/classes/TextLabel.md) in the viewport.

1. Insert a new [TextLabel](../../reference/engine/classes/TextLabel.md) into the [ScreenGui](../../reference/engine/classes/ScreenGui.md).
2. Adjust its width to see the style swap in real-time.

   

   

### 0–400 Pixel Width


   While the [TextLabel](../../reference/engine/classes/TextLabel.md) width is smaller, the `MinSize` condition is not met and the label uses its default background color and text.

   [Upstream media: TextLabel appearing magenta with ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Query-Test-Small.png)
   

   

### Over 400 Pixel Width


   As you drag the [TextLabel](../../reference/engine/classes/TextLabel.md) wider than 400 pixels, the query becomes active and the `@StyleQuery` immediately overrides the base style.

   [Upstream media: TextLabel appearing gold with ](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Query-Test-Large.png)
   

   




While manual resizing is a quick way to check responsive logic, you can also use Studio's built‑in emulation tools for more precise testing:
- Use the [Device Emulator](../../studio/testing-modes.md#device-emulation) to test how your UI responds to specific screen resolutions and [ViewportDisplaySize](../../reference/engine/classes/GuiService.md) conditions.
- Use the [Controller Emulator](../../studio/testing-modes.md#controller-simulation) to verify [PreferredInput](../../reference/engine/classes/UserInputService.md) logic, such as switching styles when a gamepad is detected.



## Style transitions

Style **transitions**, comparable to [CSS transitions](css-comparisons.md#transitions), let you tween property values over a set duration.

### Default

To tween many UI properties with the same parameters, you can set a default transition that applies to **all** properties unless another transition is explicitly set for a specific property.

1. Select **TextButton** in the **UI&nbsp;Elements** branch and then, in the main panel, add three new properties with the following values:

   <table size="small">
	 <thead>
	   <tr>
	   <th>Property</th>
	   <th>Value</th>
	   </tr>
   </thead>
	 <tbody>
     <tr>
       <td>[AutoButtonColor](../../reference/engine/classes/TextButton.md)</td>
       <td>`false`</td>
     </tr>
	   <tr>
       <td>[BackgroundColor3](../../reference/engine/classes/TextButton.md)</td>
       <td>`#335FFF`</td>
     </tr>
     <tr>
       <td>[Rotation](../../reference/engine/classes/TextButton.md)</td>
       <td>`0`</td>
     </tr>
   </tbody>
   </table>

   [Upstream media: Class style in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-New-Class.png)

2. Hover over the parent **TextButton** row, click the ⋮ button, and navigate through to **Insert**&nbsp;⟩ **Transition**.

   [Upstream media: Add default transition to a rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-Add-Default-Transition.png)

   A default transition of `1, Quad, Out, 0` inserts directly under the **TextButton** rule, indicating a transition of 1&nbsp;second, easing style [Quad](../../reference/engine/enums/EasingStyle.md), easing direction [Out](../../reference/engine/enums/EasingDirection.md), and no delay.

	 [Upstream media: Default transition highlighted in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-Default-Transition-Added.png)

3. Hover over the parent **TextButton** row, click the **⋮** button, and navigate through to **New**&nbsp;⟩ **GuiState**&nbsp;⟩ **Hover**.

   [Upstream media: Creation of state rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-Default-New-State.png)

4. For the new **Hover** modifier, add two new properties as the **targets** for the hover state.

   <table size="small">
	 <thead>
	   <tr>
	   <th>Property</th>
	   <th>Value</th>
	   </tr>
   </thead>
	 <tbody>
	   <tr>
       <td>[BackgroundColor3](../../reference/engine/classes/TextButton.md)</td>
       <td>`#33AAFF`</td>
     </tr>
     <tr>
       <td>[Rotation](../../reference/engine/classes/TextButton.md)</td>
       <td>`-5`</td>
     </tr>
   </tbody>
   </table>

	 [Upstream media: Properties on hover state rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-State-Properties.png)

5. Insert a new [TextButton](../../reference/engine/classes/TextButton.md) into the [ScreenGui](../../reference/engine/classes/ScreenGui.md) you previously [created and linked](#design-sheets). When you hover over the button in the viewport, it should gradually brighten and rotate 5 degrees counterclockwise.

   [Upstream media: Final styled state rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-Result.png)

### Token-linked

To reuse transition behaviors across multiple rules, you can define **tokens** representing the [TweenInfo](../../reference/engine/datatypes/TweenInfo.md) data type. The following rule setup creates a hover state to transition all [TextButtons](../../reference/engine/classes/TextButton.md) to/from -5 degrees rotation and a lighter background color.

1. If you haven't already, create a [token style sheet](#style-tokens) named `TokenSheet`.

   [Upstream media: New token sheet created in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-TokenSheet-New.png)

2. With the new token sheet selected, create two new tokens by clicking **Add&nbsp;a&nbsp;Token…** in the main panel.

   <table>
	 <thead>
	   <tr>
	   <th>Token Name</th>
	   <th>Type</th>
	   <th>Tween Parameters</th>
	   </tr>
   </thead>
	 <tbody>
	   <tr>
       <td>`CubicOut`</td>
       <td>[TweenInfo](../../reference/engine/datatypes/TweenInfo.md)</td>
       <td><ul><li>`Duration`&nbsp;=&nbsp;`1.25`</li><li>`EasingStyle`&nbsp;=&nbsp;`Cubic`</li><li>`EasingDirection`&nbsp;=&nbsp;`Out`</li><li>`Delay`&nbsp;=&nbsp;`0`</li></ul></td>
     </tr>
	   <tr>
       <td>`QuadInOut`</td>
       <td>[TweenInfo](../../reference/engine/datatypes/TweenInfo.md)</td>
       <td><ul><li>`Duration`&nbsp;=&nbsp;`0.5`</li><li>`EasingStyle`&nbsp;=&nbsp;`Quad`</li><li>`EasingDirection`&nbsp;=&nbsp;`InOut`</li><li>`Delay`&nbsp;=&nbsp;`0`</li></ul></td>
     </tr>
   </tbody>
   </table>

   [Upstream media: Tokens added to TokenSheet in Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-Tokens-Defined.png)

3. Select **TextButton** in the **UI&nbsp;Elements** branch and then, in the main panel, add three new properties with the following values:

   <table size="small">
	 <thead>
	   <tr>
	   <th>Property</th>
	   <th>Value</th>
	   </tr>
   </thead>
	 <tbody>
     <tr>
       <td>[AutoButtonColor](../../reference/engine/classes/TextButton.md)</td>
       <td>`false`</td>
     </tr>
	   <tr>
       <td>[BackgroundColor3](../../reference/engine/classes/TextButton.md)</td>
       <td>`#335FFF`</td>
     </tr>
     <tr>
       <td>[Rotation](../../reference/engine/classes/TextButton.md)</td>
       <td>`0`</td>
     </tr>
   </tbody>
   </table>

   [Upstream media: Class style in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-New-Class.png)

4. For each new property except for [AutoButtonColor](../../reference/engine/classes/TextButton.md), hover over its row, click the **⋮** button, and select **Insert**&nbsp;⟩ **Transition**.

   [Upstream media: Add transition to a property in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-Add-Transition.png)

5. Hover over the new **Transition** row under each property, click the **⋮** button, and select **Link&nbsp;Token**. Then, instead of entering a static value, click the `$` which appears in the value field and select the proper transition token.

   [Upstream media: Token linking workflow diagrammed in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-Tokens-Link.png)

   <table size="small">
	 <thead>
	   <tr>
	   <th>Property Transition</th>
	   <th>Transition Token</th>
	   </tr>
   </thead>
	 <tbody>
	   <tr>
       <td>[BackgroundColor3](../../reference/engine/classes/TextButton.md)</td>
       <td>`$CubicOut`</td>
     </tr>
     <tr>
       <td>[Size](../../reference/engine/classes/TextButton.md)</td>
       <td>`$QuadInOut`</td>
     </tr>
   </tbody>
   </table>

	 [Upstream media: Transition tokens linked in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-Tokens-Linked.png)

6. Hover over the parent **TextButton** row, click the **⋮** button, and navigate through to **New**&nbsp;⟩ **GuiState**&nbsp;⟩ **Hover**.

   [Upstream media: Creation of state rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-New-State.png)

7. For the new **Hover** modifier, add two new properties as the **targets** for the hover state.

   <table size="small">
	 <thead>
	   <tr>
	   <th>Property</th>
	   <th>Value</th>
	   </tr>
   </thead>
	 <tbody>
	   <tr>
       <td>[BackgroundColor3](../../reference/engine/classes/TextButton.md)</td>
       <td>`#33AAFF`</td>
     </tr>
     <tr>
       <td>[Rotation](../../reference/engine/classes/TextButton.md)</td>
       <td>`-5`</td>
     </tr>
   </tbody>
   </table>

	 [Upstream media: Properties on hover state rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-State-Properties.png)

8. Insert a new [TextButton](../../reference/engine/classes/TextButton.md) into the [ScreenGui](../../reference/engine/classes/ScreenGui.md) you previously [created and linked](#design-sheets). When you hover over the button in the viewport, it should gradually brighten and rotate 5 degrees counterclockwise.

   [Upstream media: Final styled state rule in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Transition-Rule-Result.png)

## Style themes

Style **themes** consist of sets of specific tokens that can be swapped, for example color tokens that define a "light" and "dark" theme.

### Theme creation

For extensibility, themes are organized into folders. While a single folder may suffice for most purposes, you're free to organize themes in folders like "colors" or "fonts" if desired.

1. Create a new theme folder:

   1. In the left column of the Style Editor, hover over **Themes**, click the **&CirclePlus;**, and select **New&nbsp;Theme**.
   2. Rename the new **Folder** item to **General**.

   [Upstream media: New themes folder created in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-New-Folder.png)

2. Create a new theme style sheet:

   1. Hover over the new **General** folder, click the **⋮** button, and select **New&nbsp;Theme&nbsp;StyleSheet**.
   2. Rename it to **ThemeA**.

   [Upstream media: New theme created in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-New-Theme.png)

### Theme tokens

Once a theme is constructed, you can link its tokens to various UI object properties such as the [BackgroundColor3](../../reference/engine/classes/TextButton.md) of a [TextButton](../../reference/engine/classes/TextButton.md). Theme sheets must use a common set of tokens to work correctly.

With **ThemeA** selected in the left column of the Style Editor:

1. Link three previously created [style tokens](#style-tokens) to three new theme tokens:

   <table size="small">
	 <thead>
	   <tr>
	   <th>Theme Token</th>
	   <th>Style Token</th>
	   </tr>
   </thead>
	 <tbody>
	   <tr>
       <td>`BackColor`</td>
       <td>`$Gold`</td>
     </tr>
     <tr>
       <td>`ButtonFont`</td>
       <td>`$Oswald`</td>
     </tr>
     <tr>
       <td>`ButtonTextSize`</td>
       <td>`$Text32`</td>
     </tr>
   </tbody>
   </table>

   1. Click **Add a Token…** in the main panel and enter the theme token's name.
   2. Click the `$` which appears in the value field and select the associated style token.

	 [Upstream media: Theme configured with tokens in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-ThemeA-Tokens.png)

2. In the left column of the Style Editor, select **TextButton** in the **UI&nbsp;Elements** branch.

   [Upstream media: Default class style in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-New-Class.png)

3. Link the theme's tokens to three new [TextButton](../../reference/engine/classes/TextButton.md) properties:

   <table size="small">
	 <thead>
	   <tr>
	   <th>Property</th>
	   <th>Theme Token</th>
	   </tr>
   </thead>
	 <tbody>
	   <tr>
       <td>[BackgroundColor3](../../reference/engine/classes/TextButton.md)</td>
       <td>`$BackColor`</td>
     </tr>
     <tr>
       <td>[FontFace](../../reference/engine/classes/TextButton.md)</td>
       <td>`$ButtonFont`</td>
     </tr>
     <tr>
       <td>[TextSize](../../reference/engine/classes/TextButton.md)</td>
       <td>`$ButtonTextSize`</td>
     </tr>
   </tbody>
   </table>

   1. Click **Add a Property…** in the main panel and select the necessary property.
   2. Instead of entering a static value, click the **⋮** button and select **Link&nbsp;Token**.
   3. Click the `$` which appears in the value field and select the proper theme token.

   

	 [Upstream media: Token linking workflow diagrammed in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-Theme-Configure.png)
	 

	 When linking the theme's tokens, look for **\$\[Token\] in ThemeA** in the hover‑over to know the token is coming from the **theme** and not from the global token sheet (remember that the theme already derives the global tokens).
	 

   


	 [Upstream media: Class rule configured with theme tokens in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-Class-Tokens.png)

### Theme duplication

Once you have a theme generally established, you can **duplicate** it and change various tokens to define a unique theme style.

1. In the left column of the Style Editor, hover over the **ThemeA** theme, click the **⋮** button, and select **Duplicate**.
2. Rename the duplicated theme to **ThemeB**.

   [Upstream media: Theme duplicated in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-Duplicated-Theme.png)

3. Link two of the theme's tokens to two different style tokens:

   <table size="small">
	 <thead>
	   <tr>
	   <th>Theme Token</th>
	   <th>Style Token</th>
	   </tr>
   </thead>
	 <tbody>
	   <tr>
       <td>`BackColor`</td>
       <td>`$Magenta`</td>
     </tr>
     <tr>
       <td>`ButtonTextSize`</td>
       <td>`$Text24`</td>
     </tr>
   </tbody>
   </table>

   1. To the right of the property's value field, click the **⋮** button and select **Unlink&nbsp;Token**.
   2. Click **⋮** again and select **Link Token**.
   3. In its value field, click the `$` and select the new associated style token.

   [Upstream media: Theme configured with tokens in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-ThemeB-Tokens.png)

### Theme swapping

Once you have [multiple themes](#theme-duplication), you can swap between them via the theme's folder, or via a script as outlined in [SetDerives()](../../reference/engine/classes/StyleSheet.md).

1. In the left column of the Style Editor, select the **General** folder in the **Themes** branch.
2. In the main panel, swap between the themes using the radio buttons.

   

   

### ThemeA


   [Upstream media: ThemeA swapped in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-Swapping-ThemeA.png)
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-ThemeA-Result.png)
   

   

### ThemeB


	 [Upstream media: ThemeB swapped in the Style Editor.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-Swapping-ThemeB.png)
   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-styling/SE-Themes-ThemeB-Result.png)

Related: [Subject index](../../../Indexes/ui.md) · [Reference home](../../../INDEX.md)
