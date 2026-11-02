---
title: BubbleChatConfiguration — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BubbleChatConfiguration.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BubbleChatConfiguration.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BubbleChatConfiguration

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BubbleChatConfiguration.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Allows for customization of text chat bubbles through [TextChatService](TextChatService.md).


Allows for customization of text chat bubbles through [TextChatService](TextChatService.md).
See [Bubble Chat](../../../chat/bubble-chat.md) for implementation details.


**Inherits:** [TextChatConfigurations](TextChatConfigurations.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### BubbleChatConfiguration.AdorneeName

Body part or [Attachment](Attachment.md) that bubbles will attach to.


String name of the body part or [Attachment](Attachment.md) that bubbles attach to;
if multiple instances of the same name exist, the system attaches to the
first instance found. Default is `"HumanoidRootPart"`.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.BackgroundColor3

Background color of bubbles.


[Color3](../datatypes/Color3.md) background color of bubbles. Default is
[Color3.fromRGB(250, 250, 250)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.BackgroundTransparency

Determines the background transparency of the default bubble chat as a
number between 0 and 1.


Determines the background transparency of the default bubble chat as a
number between 0 and 1. This value is multiplied with the user's
[GuiService.PreferredTransparency](GuiService.md) to create the effective
background transparency used by the bubble chat, which may be more opaque
than this value set here. Default value is 0.1.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.BubbleDuration

Time before a bubble fades out, in seconds.


Time before a bubble fades out, in seconds. Default is `30`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.BubblesSpacing

Vertical space between stacked bubbles, in pixels.


Vertical space between stacked bubbles, in pixels. Default is `6`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.Enabled

Whether text chat bubbles are enabled.


Whether text chat bubbles are enabled. Default is `false`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.Font

[Font](../datatypes/Font.md) of the bubble text.


[Font](../datatypes/Font.md) of the bubble text. Default is [Font.GothamMedium](../enums/Font.md).


**Type:** Enum.Font

**Tags:** ["Hidden"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.FontFace

[Font](../datatypes/Font.md) of the bubble text.


[Font](../datatypes/Font.md) of the bubble text. Similar to
[BubbleChatConfiguration.Font](BubbleChatConfiguration.md) but allows setting fonts that don't
exist in [Font](../enums/Font.md).


**Type:** Datatype.Font

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.LocalPlayerStudsOffset

Offset of bubbles from their adornee, in studs.


If adorned to the local player, [Vector3](../datatypes/Vector3.md) offset of bubbles from
their adornee, in studs, relative to the camera orientation.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.MaxBubbles

Maximum number of text chat bubbles shown per user.


Maximum number of text chat bubbles shown per user. If the number of
bubbles exceeds this maximum, the system removes bubbles from the oldest
one. Default is `3`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.MaxDistance

Maximum distance from the camera that bubbles are shown.


Maximum distance from the camera that bubbles are shown. Default is `100`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.MinimizeDistance

Distance from the camera when bubbles turn into a single bubble with an
ellipsis to indicate chatter.


Distance from the camera when bubbles turn into a single bubble with an
ellipsis (**&ctdot;**) to indicate chatter.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.TailVisible

Determines if the tail at the bottom of the text chat bubbles is visible.


Determines if the tail at the bottom of the text chat bubbles is visible.
Default is `True`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.TextColor3

Color of bubble text.


[Color3](../datatypes/Color3.md) color of bubble text. Default is
[Color3.fromRGB(57, 59, 61)](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.TextSize

Size of bubble text.


Size of bubble text. Default is `16`.


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

### BubbleChatConfiguration.VerticalStudsOffset

Extra space between bubbles and their adornee, in studs.


Extra space between bubbles and their adornee, in studs. Default is `0`.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Chat"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bubblechatconfiguration) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
