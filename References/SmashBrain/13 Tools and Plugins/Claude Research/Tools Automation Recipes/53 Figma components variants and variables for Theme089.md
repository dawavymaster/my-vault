---
title: "Figma components variants and variables for Theme089"
tags: [tools, figma, ui, components, variables, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Figma components, variants and variables for Theme089

## Purpose
Build SMASH UI pieces (buttons, ability cards, rarity frames, panels) as Figma **components with variants**, bound to **variables** for colour and spacing. A rarity colour change or a state change (normal, hover, pressed, cooldown) is then one edit, not twenty. This recipe follows the owner's Theme089 / Inked Steel rule and the anti-AI-look rule.

## Mechanism (Figma Plugin API)
- **Components:**
  - `figma.createComponent()` makes a component;
  - `figma.combineAsVariants(nodes, parent, index?)` combines several components into a ComponentSet (there is no `createComponentSet`, because empty sets aren't allowed);
  - variant names use `Property=Value` pairs, for example `State=Cooldown, Key=X`.
- **Variables:**
  - `figma.variables` offers `getLocalVariablesAsync(type?)`, `getVariableByIdAsync`, `getVariableCollectionByIdAsync`, and creation functions;
  - the synchronous getters are deprecated and throw under dynamic-page documents;
  - paints are bound through `setBoundVariableForPaint`, which **returns a new paint that must be reassigned**;
  - numeric fields (padding, radius, gap) are bound with `node.setBoundVariable(field, variable)`.
- **Descriptions** go only on COMPONENT or COMPONENT_SET nodes (figma-use rule 3a).
- **Fonts** must be loaded before any text node is touched, including when appending or binding.

## Recipe: rarity colour collection and card variants (sketch)
```js
// 1) collection + variables
const col = figma.variables.createVariableCollection("SMASH Rarity");
const mode = col.modes[0].modeId;
const rarity = {Common:[0.16,0.42,0.86], Uncommon:[0.2,0.62,0.28], Rare:[0.52,0.27,0.78], Legendary:[0.85,0.66,0.18], Mythical:[0.78,0.16,0.16], Special:[0.95,0.95,0.95]};
const vars = {};
for (const [k, [r, g, b]] of Object.entries(rarity)) {
  const v = figma.variables.createVariable(`rarity/${k}`, col, "COLOR");
  v.setValueForMode(mode, {r, g, b, a: 1}); vars[k] = v.id;
}
return {collection: col.id, vars};
```
```js
// 2) one card component per rarity, bound fill, then combine (ids from step 1 passed as literals)
const varIds = {"Common": "VariableID:1:2" /* ... */};
const comps = [];
for (const [k, id] of Object.entries(varIds)) {
  const c = figma.createComponent(); c.name = `Rarity=${k}`; c.resize(220, 300);
  const v = await figma.variables.getVariableByIdAsync(id);
  const base = {type: "SOLID", color: {r: 1, g: 1, b: 1}};
  c.fills = [figma.variables.setBoundVariableForPaint(base, "color", v)];
  comps.push(c);
}
const set = figma.combineAsVariants(comps, figma.currentPage);
set.name = "HeroCard"; set.description = "Hero card background by rarity (owner colour key).";
return {set: set.id, variants: comps.map(c => c.id)};
```
The `createVariableCollection`, `createVariable` and `setValueForMode` names come from the Variables guide referenced in the figma-use skill (`references/variable-patterns.md`). Read it before running.

## Applying it to SMASH
- **Rarity colours come from the owner's key:** Common blue, Uncommon green, Rare purple, Legendary gold, Mythical red, Special white (Superboy-Prime). The RGB values above are placeholders. Sample the exact colours from the reference card (`11 UI and UX/SMASH UI/refs/owner-73`) with the [palette tools](60%20MCP%20servers%20beyond%20track%20C%20-%20decisions.md) or PIL.
- **Ability cards (X/C/V/G/Q) keep their original text size** (owner exception 2026-10-10). Encode that as a fixed text style, not a variable that scales.
- **Reuse Theme089 assets.** First run `search_design_system`. If Theme089 chrome exists as components (window art, gold PanelArt, bevel buttons, badges), instance them. Don't redraw.
- **Anti-AI look:** no thin coloured outline strokes on rounded rectangles, no corner glints. The [E anti-AI-look checklist](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md) is the acceptance gate.

## Failure checklist
- A bound paint not reassigned, so the binding is silently lost.
- Synchronous variable getters (deprecated).
- Descriptions set on frames or instances.
- New colours invented instead of sampled from references.
- Redrawing chrome that exists as components.
- Variants with inconsistent property names (`State=cooldown` versus `State=Cooldown`).

## Sources
- Figma Plugin API pages fetched 2026-10-25:
  - [combineAsVariants](https://developers.figma.com/docs/plugins/api/properties/figma-combineasvariants/): signature, and why there is no createComponentSet;
  - [figma.variables](https://developers.figma.com/docs/plugins/api/figma-variables/): async getters, deprecated sync getters.
- `figma-use` SKILL.md rules 3a, 8, 10, 15 and 17 (local).
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): the rarity key, ability card text exception, Theme089 reuse and no AI-look borders.

## Evidence limits
The creation calls `createVariableCollection(name)`, `createVariable(name, collection, "COLOR")` and `setValueForMode(modeId, {r, g, b, a})` were confirmed against the figma-use skill's `references/variable-patterns.md` (plugin cache 2.2.127) on 2026-10-25. Neither snippet has been run in Figma.

## Next exercise
Read the `variable-patterns.md` reference in the figma-use skill. Then build the rarity collection in a scratch Figma file and return the variable ids.

Related: [Track P index](INDEX.md) · [51 session](51%20Figma%20MCP%20session%20recipe.md) · [54 export pipeline](54%20Figma%20to%20Roblox%20export%20pipeline.md) · [E anti-AI-look](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/INDEX.md)
