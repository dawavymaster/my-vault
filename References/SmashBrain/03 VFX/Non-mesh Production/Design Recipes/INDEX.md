---
title: Non-mesh VFX design recipes
date: 2026-10-16
tags: [index, vfx, non-mesh, recipes, ai-authoring]
---

# Non-mesh VFX design recipes

Six original production specifications develop the earlier general direction guidance into concrete spatial assemblies. Each gives layer roles, carriers, coordinate space, orientation, phase behavior, AI authoring controls, rejection cases and a reduced tier. None requires importing a visible custom effect mesh. These are proposed prototypes, not completed or profiled effects.

## Recipes

- [Hellfire tongues and detached smoke](01%20Hellfire%20tongues%20and%20detached%20smoke.md) — 758 body words.
- [A charge aura that preserves the fighter](02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md) — 778 body words.
- [A directed beam with source travel and contact](03%20A%20directed%20beam%20with%20source%20travel%20and%20contact.md) — 815 body words.
- [Lightning with stable connections and brief branches](04%20Lightning%20with%20stable%20connections%20and%20brief%20branches.md) — 809 body words.
- [Spatial magic with an open center](05%20Spatial%20magic%20with%20an%20open%20center.md) — 777 body words.
- [Blade speed contact sparks and ground dust](06%20Blade%20speed%20contact%20sparks%20and%20ground%20dust.md) — 850 body words.

## Evidence and scope

Total: 4,787 counted body words across six recipes. See the [source and evidence manifest](Records/design-recipes-manifest.json) for counting rules, primary URLs and limitations. The helper read Roblox documentation, creator breakdown text and Riot production guidance. Embedded videos/images were not visually reviewed here; no downloaded media, live edits, imported assets or runtime performance results are claimed.

The recipes adapt the documented identities of Ghost Rider, Goku, Green Lantern, Thor, Flash, Doctor Strange and Deathstroke. They do not change the roster, existing approved locomotion, Theme089/Inked Steel, targeting, damage or G-only control denial. Historical kit prose is context, not authorization to revive outdated mechanics. E-RIDE is excluded.

AI output must remain editable and must be visually inspected after saving. A generated atlas, a written layer graph and an execution pass are different evidence from a convincing effect in the target engine. Reference access does not supply asset-reuse rights.

Related: [VFX production specialist](../../../14%20Studio%20Production/Agents/VFX%20Production%20Specialist.md), [Previous spatial assembly guidance](../../R6%20Production/Direction%20and%20VFX/Non-mesh%203D%20effects%20are%20spatial%20assemblies.md).

<!-- nonmesh-review-lifecycle -->
## Shared cancellation and reuse contract

Every recipe, including normal fire extinction and spatial-magic closure, also inherits [effect birth, cancellation and replay authority](../Engine%20and%20Lifecycle/05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) and the [offline lifecycle counterexamples](../Lab/Logical%20timing%20does%20not%20guarantee%20identical%20rendering.md). Specify cancellation before release, after release, stale callbacks, owner removal and pooled reuse before a later implementation is accepted.
<!-- /nonmesh-review-lifecycle -->
