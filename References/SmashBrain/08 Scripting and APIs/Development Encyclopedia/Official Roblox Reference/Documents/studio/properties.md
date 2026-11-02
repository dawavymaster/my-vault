---
title: Properties window — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: studio/properties.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/properties.md
license: CC-BY-4.0 prose; MIT code samples
---

# Properties window

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/studio/properties.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The **Properties** window, accessible from Studio's **Window** menu or **Home** tab toolbar, allows you to adjust certain properties of a selected object to change how the object looks and behaves. Additionally, you can manage [tags](#instance-tags) and configure instance [attributes](#instance-attributes) at the bottom of the window.

[Upstream media: Properties highlighted in Studio](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/general/Toolbar-Properties.png)

When you select an object, the window's header bar changes to reflect the object's class and name, and its properties are divided into sections. For example, a [MeshPart](../reference/engine/classes/MeshPart.md) includes sections like **Appearance** and **Transform** which respectively allow you to change its appearance and transform its [Size](../reference/engine/classes/BasePart.md), [CFrame](../reference/engine/classes/BasePart.md), and origin.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Sections-Example.png)



You can collapse or expand any section or subsection by clicking the small arrow to the left of its name. After you expand or collapse a section, it remains expanded or collapsed for other objects of the same class, as well as related objects that share the same property grouping.



Some properties are collapsed by default, but you can expand them by clicking the small arrow next to its name. For instance, [BaseParts](../reference/engine/classes/BasePart.md) contain a [Position](../reference/engine/classes/BasePart.md) property which represents an **X**, **Y**, **Z** coordinate in the 3D world. In Studio, these coordinates can be entered in two ways:

<GridContainer numColumns="2">
  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Input-Combined.png)
    
All three coordinates typed into the parent **Size** field, separated by commas

  

  

    [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Input-Expanded.png)
    
Property expanded and an individual size vector typed into the **X**, **Y**, and **Z** fields

  

</GridContainer>



After you expand or collapse a property, it remains expanded or collapsed for other objects of the same class, as well as related objects that share the same property.



## Property filter

You can filter properties by typing a search query into the **Filter Properties** input near the top of the window. For example, filtering by the letters "velo" finds all properties containing them, such as **AssemblyLinear<u>Velo</u>city** and **AssemblyAngular<u>Velo</u>city**. Quickly access this input by pressing <kbd>Ctrl</kbd><kbd>Shift</kbd><kbd>P</kbd> (Windows) or <kbd>⌘</kbd><kbd>Shift</kbd><kbd>P</kbd> (Mac).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Instance-Filtered.png)

## Instance tags

The **Tags** section allows you to apply specific tags for use with [CollectionService](../reference/engine/classes/CollectionService.md). Tags are sets of strings applied to instances that replicate from the server to the client. They are also serialized when places are saved.

To add tags to an instance through the **Properties** window:

1. Select the instance, scroll to the **Tags** section, and click the **+** button.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Add-Tag-Button.png)

1. In the popup window, enter a new tag name **or** select a tag you've already created for any other instance from the list below the input field. The tag will appear within the **Tags** section.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Set-Tag.png)

1. If necessary, you can remove an existing tag by clicking the **&times;** icon.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Remove-Tag-Button.png)

## Instance attributes

**Attributes** allow you to customize instances with your own data. They are similar to built-in object properties, but you can create and modify your own attributes for any instance. Key features include:

- Attributes can be created, edited, and deleted directly within Studio or through scripting (see [properties and attributes](../scripting/attributes.md) for script commands to create, set, get, and delete attributes).
- Attributes and their values are saved with your place and assets.
- Value changes can be viewed in real time and are **replicated** so that clients can access them immediately.

You can store the following types/values in attributes:



	

		<ul>
			<li>[string](../luau/strings.md)</li>
			<li>[boolean](../luau/booleans.md)</li>
			<li>[number](../luau/numbers.md)</li>
			<li>[UDim](../reference/engine/datatypes/UDim.md)</li>
		</ul>
	

	

		<ul>
			<li>[UDim2](../reference/engine/datatypes/UDim2.md)</li>
			<li>[BrickColor](../reference/engine/datatypes/BrickColor.md)</li>
			<li>[Color3](../reference/engine/datatypes/Color3.md)</li>
			<li>[Vector2](../reference/engine/datatypes/Vector2.md)</li>
		</ul>
	

	

		<ul>
			<li>[Vector3](../reference/engine/datatypes/Vector3.md)</li>
			<li>[CFrame](../reference/engine/datatypes/CFrame.md)</li>
			<li>[NumberSequence](../reference/engine/datatypes/NumberSequence.md)</li>
			<li>[ColorSequence](../reference/engine/datatypes/ColorSequence.md)</li>
		</ul>
	

	

		<ul>
			<li>[NumberRange](../reference/engine/datatypes/NumberRange.md)</li>
			<li>[Rect](../reference/engine/datatypes/Rect.md)</li>
			<li>[Font](../reference/engine/datatypes/Font.md)</li>
		</ul>
	





New attributes can be created and modified in Studio as follows:

1. Select the instance, scroll to the **Attributes** section, and click the **+** button.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Add-Attribute-Button.png)

1. In the popup window, enter the attribute **Name**, select its **Type**, and click **Save**.
1. The new attribute will appear with a default value that you can change just like any other property.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Set-Attribute.png)

1. If necessary, you can rename or delete an attribute by clicking the gear icon.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Rename-Delete-Attribute-Button.png)

## Configurable defaults

The **configurable defaults** feature allows you to save properties from a selected [Instance](../reference/engine/classes/Instance.md) as the new default for that type, reset them as needed, and share them from a local file if desired. Use cases include:

- A default [MeshPart](../reference/engine/classes/MeshPart.md) instance where [Anchored](../reference/engine/classes/BasePart.md) is `true`, so that every new [MeshPart](../reference/engine/classes/MeshPart.md) inserted into the 3D workspace is anchored.
- A set of default [mechanical constraints](../physics/mechanical-constraints.md) with physical behaviors that match the type of mechanisms you're currently building, such as massive vehicles vs. smaller machines with less mass.
- A set of default [light](../effects/light-sources.md) sources ([PointLight](../reference/engine/classes/PointLight.md), [SpotLight](../reference/engine/classes/SpotLight.md), [SurfaceLight](https://create.roblox.com/docs/reference/engine/classes/SurfaceLight.md%29), each with [Brightness](../reference/engine/classes/Light.md) that suits the environment you're designing.

To **set** a specific instance as the default:

1. Select the instance in the 3D viewport or [Explorer](explorer.md) hierarchy.
2. From Studio's main **Edit** menu, select **Save&nbsp;as&nbsp;Default&nbsp;[Instance]**. A toast notification will indicate that the default has been updated, and newly inserted instances of that type will match the default properties.

   [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/studio/properties/Default-Properties-Toast.jpg)

	 

	 Instance defaults are saved **locally** on each machine to a `DefaultInstances.rbxm` file, not to your Roblox or group account. The location of this directory can be changed in Studio's settings (<kbd>Alt</kbd><kbd>S</kbd> or <kbd>⌥</kbd><kbd>S</kbd>) under the **Studio** tab&nbsp;⟩ **Instance&nbsp;Defaults&nbsp;Dir**.
	 


To **reset** a configurable default instance:

1. Select any instance of that type in the 3D viewport or [Explorer](explorer.md) hierarchy.
2. From Studio's main **Edit** menu, select **Reset&nbsp;Default&nbsp;[Instance]**. Existing instances of that type will retain their properties, but newly inserted instances will use Studio's default properties.



Note the following exceptions and behavioral rules to default instances:

- The **positional** instance properties [BasePart.Position](../reference/engine/classes/BasePart.md), [BasePart.CFrame](../reference/engine/classes/BasePart.md), [PVInstance.Origin](../reference/engine/classes/PVInstance.md), and [Model.WorldPivot](../reference/engine/classes/Model.md) are **not** affected by default properties, but rather are overridden by Studio insertion rules and workflows. However, [GuiObject.Position](../reference/engine/classes/GuiObject.md) and positional properties for [Attachments](../reference/engine/classes/Attachment.md) ([Position](../reference/engine/classes/Attachment.md), [WorldCFrame](../reference/engine/classes/Attachment.md), [WorldPosition](https://create.roblox.com/docs/reference/engine/classes/Attachment.md%29) are stored/maintained in configured defaults of those instance types.
- Studio's **Group as Model** (<kbd>Ctrl</kbd><kbd>G</kbd> or <kbd>⌘</kbd><kbd>G</kbd>) and **Group&nbsp;as&nbsp;Folder** (<kbd>Ctrl</kbd><kbd>Alt</kbd><kbd>G</kbd> or <kbd>⌘</kbd><kbd>⌥</kbd><kbd>G</kbd>) actions do **not** use the instance defaults for [Model](../reference/engine/classes/Model.md) or [Folder](../reference/engine/classes/Folder.md), respectively.

Related: [Subject index](../../Indexes/studio.md) · [Reference home](../../INDEX.md)
