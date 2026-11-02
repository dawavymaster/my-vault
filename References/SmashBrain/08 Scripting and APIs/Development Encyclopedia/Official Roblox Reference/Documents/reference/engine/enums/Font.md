---
title: Font — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/Font.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/Font.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Font

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/Font.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines the font used to render text in GUI objects such as
Class.TextLabel, Class.TextButton, and Class.TextBox. This is a legacy
property. For new work, use [Font](../datatypes/Font.md),
[FontFace](../classes/TextLabel.md), and [FontFace](../classes/TextButton.md)
instead.


The `Font` enum is used in [TextBox](../classes/TextBox.md), [TextLabel](../classes/TextLabel.md),
[TextButton](../classes/TextButton.md), and similar GUI objects to determine how the element will
render its text.

See also [Font](../datatypes/Font.md) as a newer alternative to this enum which
encapsulates fonts as a datatype and provides access to more fonts than this
enum allows.


## Items

### Legacy

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Legacy.png)


**Value:** 0

### Arial

`Arial` has been removed. Using it will map to the `Arimo` font family of
the [Font](../datatypes/Font.md) data type.


**Value:** 1

### ArialBold

`ArialBold` has been removed. Using it will map to the `Arimo` font family
of the [Font](../datatypes/Font.md) data type.


**Value:** 2

### SourceSans

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/SourceSans.png)


**Value:** 3

### SourceSansBold

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/SourceSansBold.png)


**Value:** 4

### SourceSansLight

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/SourceSansLight.png)


**Value:** 5

### SourceSansItalic

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/SourceSansItalic.png)


**Value:** 6

### Bodoni

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Bodoni.png)


**Value:** 7

### Garamond

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Garamond.png)


**Value:** 8

### Cartoon

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Cartoon.png)


**Value:** 9

### Code

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Code.png)


**Value:** 10

### Highway

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Highway.png)


**Value:** 11

### SciFi

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/SciFi.png)


**Value:** 12

### Arcade

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Arcade.png)


**Value:** 13

### Fantasy

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Fantasy.png)


**Value:** 14

### Antique

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Antique.png)


**Value:** 15

### SourceSansSemibold

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/SourceSansSemibold.png)


**Value:** 16

### Gotham

`Gotham` has been removed. Using it will map to the `Montserrat` font
family of the [Font](../datatypes/Font.md) data type.


**Value:** 17

### GothamMedium

`GothamMedium` has been removed. Using it will map to the `Montserrat`
font family of the [Font](../datatypes/Font.md) data type.


**Value:** 18

### GothamBold

`GothamBold` has been removed. Using it will map to the `Montserrat` font
family of the [Font](../datatypes/Font.md) data type.


**Value:** 19

### GothamBlack

`GothamBlack` has been removed. Using it will map to the `Montserrat` font
family of the [Font](../datatypes/Font.md) data type.


**Value:** 20

### AmaticSC

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/AmaticSC.png)


**Value:** 21

### Bangers

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Bangers.png)


**Value:** 22

### Creepster

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Creepster.png)


**Value:** 23

### DenkOne

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/DenkOne.png)


**Value:** 24

### Fondamento

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Fondamento.png)


**Value:** 25

### FredokaOne

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/FredokaOne.png)


**Value:** 26

### GrenzeGotisch

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/GrenzeGotisch.png)


**Value:** 27

### IndieFlower

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/IndieFlower.png)


**Value:** 28

### JosefinSans

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/JosefinSans.png)


**Value:** 29

### Jura

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Jura.png)


**Value:** 30

### Kalam

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Kalam.png)


**Value:** 31

### LuckiestGuy

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/LuckiestGuy.png)


**Value:** 32

### Merriweather

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Merriweather.png)


**Value:** 33

### Michroma

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Michroma.png)


**Value:** 34

### Nunito

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Nunito.png)


**Value:** 35

### Oswald

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Oswald.png)


**Value:** 36

### PatrickHand

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/PatrickHand.png)


**Value:** 37

### PermanentMarker

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/PermanentMarker.png)


**Value:** 38

### Roboto

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Roboto.png)


**Value:** 39

### RobotoCondensed

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/RobotoCondensed.png)


**Value:** 40

### RobotoMono

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/RobotoMono.png)


**Value:** 41

### Sarpanch

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Sarpanch.png)


**Value:** 42

### SpecialElite

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/SpecialElite.png)


**Value:** 43

### TitilliumWeb

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/TitilliumWeb.png)


**Value:** 44

### Ubuntu

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Ubuntu.png)


**Value:** 45

### BuilderSans

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/BuilderSans.png)

See [Builder Font License](../../../resources/builder-font-license.md).


**Value:** 46

### BuilderSansMedium

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/BuilderSansMedium.png)

See [Builder Font License](../../../resources/builder-font-license.md).


**Value:** 47

### BuilderSansBold

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/BuilderSansBold.png)

See [Builder Font License](../../../resources/builder-font-license.md).


**Value:** 48

### BuilderSansExtraBold

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/BuilderSansExtraBold.png)

See [Builder Font License](../../../resources/builder-font-license.md).


**Value:** 49

### Arimo

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/Arimo.png)


**Value:** 50

### ArimoBold

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/Font/ArimoBold.png)


**Value:** 51

### Unknown

Set when the GUI object's font face is set to a [Font](../datatypes/Font.md) that has
no corresponding enum value.


**Value:** 100

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
