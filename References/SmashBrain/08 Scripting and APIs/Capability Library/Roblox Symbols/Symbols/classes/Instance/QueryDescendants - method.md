---
title: Instance:QueryDescendants — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Instance/methods/Instance:QueryDescendants
owner: Instance
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Instance.yaml
source_sha256: c33d7492848cbfc84df6e94edae30c3dbe128ed8a3303fffb33cf6a05b22731e
member_sha256: 2f7e2cb589fe5f813977db23f0f13c460ecd238f3f572cc733263c6ce406a7ae
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Instance.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Instance:QueryDescendants — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#instance) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "NotBrowsable"]`.

Owner declared inheritance: [Object](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Object.md).

### Declaration

```text
Instance:QueryDescendants(selector: string) -> Instances
```

Returns an array containing all descendants of the instance that match the
`selector` string.

This object method returns an array that contains all descendants of the
object that match the provided `selector` string. `selector` can include
multiple selectors and combinators to match characteristics such as the
class name, instance name, and hierarchy relationships, as well as
specific values of instance properties and attributes. The `selector`
grammar is similar to the one used in [StyleRule](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/StyleRule.md), with only a few
differences regarding which parts of the grammar are supported or not.

#### Selectors

- `ClassName` — Matches instances of the specified class in a
  [Object:IsA()](../Object/IsA%20-%20method.md) relationship.
- `.Tag` — Matches instances tagged with a [CollectionService](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CollectionService.md) tag.
- `#Name` — Matches instances of a specific [Instance.Name](Name%20-%20property.md).
- `[property = value]` — Matches instances which have the specified
  property and that property has the specified value. Boolean, number, and
  string values are supported. Letters, numbers, `_`, and `-` can be used
  without putting the value in quotation marks.
- `[$attribute]` — Matches instances which have the specified
  [attribute](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/studio/properties.md) set.
- `[$attribute = value]` — Matches instances which have the specified
  attribute **and** that attribute has the specified value. Same
  limitations apply as for property selectors. If you want to check for
  the absence of an attribute, do not query it as `nil`; instead use the
  `:not` pseudo‑class as in `:not([$attribute])`.

Selectors can also be combined. For example,
`Model.Apple[$Variety = Fuji][$Flavor = 4]` will match instances which are
a [Model](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Model.md) tagged as `Apple` and which have a `Variety` attribute
equal to `Fuji` as well as a `Flavor` attribute equal to `4`.

```lua
local Workspace = game:GetService("Workspace")

-- Get all MeshPart descendants
print(Workspace:QueryDescendants("MeshPart"))

-- Get all descendants tagged as "Fruit"
print(Workspace:QueryDescendants(".Fruit"))

-- Get all descendants with the name "RedTree"
print(Workspace:QueryDescendants("#RedTree"))

-- Get all descendants with CanCollide property set to false
print(Workspace:QueryDescendants("[CanCollide = false]"))

-- Get all descendants with a "FuelCapacity" attribute assigned
print(Workspace:QueryDescendants("[$FuelCapacity]"))
-- Get all descendants with a "FuelCapacity" attribute set to 75
print(Workspace:QueryDescendants("[$FuelCapacity = 75]"))
```

#### Combinators

Combinators let you mix basic selectors to match deeper hierarchy
relationships.

- `>` — Matches instances that are **direct children** of the previous
  filter matches.

- `>>` — Matches instances that are **descendants** of the previous filter
  matches. This is the default first filter, meaning that `SpotLight.Red`
  is the same as `>> SpotLight.Red`.

- `,` — Specifies a list of multiple independent selectors for the
  descendant query. Only elements matching the filter are placed in the
  returned array; `nil` will not be included for non‑matches in a query
  list.

```lua
local Workspace = game:GetService("Workspace")

-- Get direct children of any Model that are tagged as "SwordPart"
print(Workspace:QueryDescendants("Model > .SwordPart"))

-- Get direct children which are a Part and are tagged as "Apple"
print(Workspace:QueryDescendants("> Part.Apple"))

-- Get descendants of any Model with an attribute "OnFire" set to true
print(Workspace:QueryDescendants("Model >> [$OnFire = true]"))

-- Get MeshPart descendants tagged as "SwordPart" OR with an attribute "OnFire" set to true
print(Workspace:QueryDescendants("MeshPart.SwordPart, MeshPart[$OnFire = true]"))
```

#### Pseudo-class selectors

- `:not(complex-selector-list)` — Allows selecting instances which do
  **not** match any of the selectors inside, effectively performing a
  negation of the selectors. Since the expression inside is a list of
  complex selectors, it's possible to filter based on multiple conditions.

- `:has(relative-selector-list)` — Allows selecting instances based on
  which instances they contain inside. The selector list is evaluated
  relative to each instance.

```lua
local Workspace = game:GetService("Workspace")

-- Get all descendants which are NOT of class SpotLight
print(Workspace:QueryDescendants(":not(SpotLight)"))
-- Get all descendants which are NOT of class SpotLight OR PointLight
print(Workspace:QueryDescendants(":not(SpotLight, PointLight)"))
-- Get all descendants which do NOT have an attribute "OnFire"
print(Workspace:QueryDescendants(":not([$OnFire])"))
-- Get all descendants EXCEPT children of a Model tagged as "SwordPart"
print(Workspace:QueryDescendants(":not(Model > .SwordPart)"))

-- Get descendants which contain a Tool instance as their own descendant
print(Workspace:QueryDescendants(":has(Tool)"))
-- Get MeshPart descendants which contain a direct child tagged as "SwordPart"
print(Workspace:QueryDescendants("MeshPart:has(> .SwordPart)"))

-- Get MeshPart descendants with direct children NOT of SurfaceAppearance or Texture class
print(Workspace:QueryDescendants("MeshPart:has(> :not(SurfaceAppearance, Texture))"))
```

### Parameters

**selector** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Selector string used to filter elements.

### Returns

**Result 1** — `Instances`

An array of instances (empty if nothing matched the selector).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "CustomLuaState"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [],
  "simulationAccess": true
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Instance.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Instance#QueryDescendants) · [Exact member record](../../../Records/Members/100ef014ee63cac5c8f0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
