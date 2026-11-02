---
title: TextService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/TextService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# TextService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/TextService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Service internally responsible for handling the display of text.


`TextService` is internally responsible for handling the display of text.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### TextService:FilterAndTranslateStringAsync

Filters and translates a string.


This method is no longer supported and should not be used. Translating
chat messages is only available via [TextChatService](TextChatService.md).


**Parameters**

- stringToFilter (`string`): 

- fromUserId (`int64`): 

- targetLocales (`Array`): 

- textContext (`TextFilterContext`): 

**Returns**

- result (`TextFilterTranslatedResult`): 

**Tags:** ["Yields"]

**Deprecation Message:** This method is no longer supported and should not be used. All calls
return an empty object.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### TextService:FilterStringAsync

Filters a string being received from a user and returns a


This method filters a string being received from a user and returns a
[TextFilterResult](TextFilterResult.md) which can be used to distribute the correctly
filtered text accordingly.

This method should be called once each time a user submits a message. If
it fails, do not display the text to any user.

See [text filtering](../../../ui/text-filtering.md) for usage guidelines
and examples.

#### Notes

- This method always yields to make a text filtering service call.
- This method may throw if there is a service error that cannot be
  resolved. In such cases, do not retry the request, as this method
  implements its own retry logic internally.
- This method currently throws if `fromUserId` is not online on the
  current server.


**Code Samples:** ["pet-name-filter-example"]

**Parameters**

- stringToFilter (`string`): The text to be filtered.


- fromUserId (`int64`): The [Player.UserId](Player.md) of the player filtering the text.


- textContext (`TextFilterContext`): The context that the filtered message will be used in. This parameter
does not impact the filtered result of the query and is only used to
improve Roblox's text filtering.


**Returns**

- result (`TextFilterResult`): A [TextFilterResult](TextFilterResult.md) that wraps the filtered text and exposes
methods for retrieving it in the form appropriate for each audience.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### TextService:GetFamilyInfoAsync

Returns a table containing the name and faces of a font family.


Returns a table containing the name and faces of a font family. If the
font family has already been loaded by a previous call to
`GetFamilyInfoAsync()`, [ContentProvider:PreloadAsync()](ContentProvider.md), or a text
object with the [TextLabel.FontFace](TextLabel.md) property set, then the method
returns without yielding.

This method can fail because of network errors and should be wrapped in
`LuaGlobals.pcall()` to catch and handle errors.


**Code Samples:** ["TextService-GetFamilyInfoAsync-1"]

**Parameters**

- assetId (`ContentId`): Asset ID of the font family to look up.


**Returns**

- result (`Dictionary`): The information about the font family.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### TextService:GetTextBoundsAsync

Computes the [Vector2](../datatypes/Vector2.md) dimensions (in pixels) that will be taken
up with text when using a [GetTextBoundsParams](GetTextBoundsParams.md) object.


Computes the [Vector2](../datatypes/Vector2.md) dimensions (in pixels) that will be taken
up with text when using parameters defined in a
[GetTextBoundsParams](GetTextBoundsParams.md) object. This method is similar to
[GetTextSize()](TextService.md) but uses the
[Font](../datatypes/Font.md) object which has access to more fonts than [Font](../enums/Font.md).

This method is a useful alternative to the `TextBounds` property of the
[TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md%29/%5BTextButton%5D%28TextButton) objects, since `GetTextBoundsAsync()`
can calculate the dimensions required by a particular text string in a
[TextLabel](TextLabel.md) or [TextButton](TextButton.md) before such an object is created
or text property set.

This is a yielding method because some fonts may need to be loaded in
order to measure them. As a result, it should be wrapped in
`LuaGlobals.pcall()` to catch and handle errors. If the font is
already loaded, it will not yield; [ContentProvider:PreloadAsync()](ContentProvider.md)
can be used to make sure a font is loaded.


**Code Samples:** ["TextService-GetTextBoundsAsync-1"]

**Parameters**

- params (`GetTextBoundsParams`): A reference to a [GetTextBoundsParams](GetTextBoundsParams.md) object.


**Returns**

- result (`Vector2`): The size of the text as a [Vector2](../datatypes/Vector2.md).


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### TextService:GetTextSize

Computes the [Vector2](../datatypes/Vector2.md) dimensions (in pixels) that will be taken
up with text when using the specified formatting parameters and size
constraints.


Computes the [Vector2](../datatypes/Vector2.md) dimensions (in pixels) that will be taken
up with text when using the specified formatting parameters and size
constraints.

This method is a useful alternative to the `TextBounds` property of the
[TextLabel](https://create.roblox.com/docs/reference/engine/classes/TextLabel.md%29/%5BTextButton%5D%28TextButton) objects, since `GetTextSize()` can
calculate the dimensions required by a particular text string in a
[TextLabel](TextLabel.md) or [TextButton](TextButton.md) before such an object is created
or text property set.

This method is limited to fonts under [Font](../enums/Font.md). To access more fonts
under [Font](../datatypes/Font.md), use
[GetTextBoundsAsync()](TextService.md) instead.


**Code Samples:** ["textservice-getting-the-text-size"]

**Parameters**

- string (`string`): The string for which the text size is to be calculated.


- fontSize (`int`): The integer representing the font size used. Does not accept an
[FontSize](../enums/FontSize.md) value.


- font (`Enum.Font`): The font used.


- frameSize (`Vector2`): The [GuiBase2d.AbsoluteSize](GuiBase2d.md) of the text object to be used.
Required to compute how the text will wrap.


**Returns**

- result (`Vector2`): The size of the space required, in pixels, by the string with the
specified formatting.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

### TextService:GetTextSizeOffsetAsync

Returns the offset used to up-scale text based on the current
[GuiService.PreferredTextSize](GuiService.md) setting.


Returns the offset used to up-scale text based on
[GuiService.PreferredTextSize](GuiService.md), a property which may change through
the player's setting in the Roblox or in‑experience **Settings** menus.

This offset can be used as an additive value to adjust the core height
value of a [TextLabel](TextLabel.md) or [TextButton](TextButton.md) based on
[PreferredTextSize](GuiService.md).

Note that, currently, the `fontSize` and `font` parameters do not affect
the outcome and this method returns merely the offset as described above.
Also note that this method can fail because of network errors and should
be wrapped in `LuaGlobals.pcall()` to catch and handle errors.


**Code Samples:** ["TextService-GetTextSizeOffsetAsync"]

**Parameters**

- fontSize (`int`): The font size, in offsets. This parameter currently does not affect
the returned offset.


- font (`Datatype.Font`): The font. This parameter currently does not affect the returned
offset.


**Returns**

- result (`float`): The offset, in pixels, to add to the height of a [TextLabel](TextLabel.md) or
[TextButton](TextButton.md) to up-scale it for the player's current
[PreferredTextSize](GuiService.md) setting.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#textservice) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
