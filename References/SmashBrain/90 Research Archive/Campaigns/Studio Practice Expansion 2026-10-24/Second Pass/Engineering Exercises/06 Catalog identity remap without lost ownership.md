---
title: "Catalog identity remap without lost ownership"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "asset-identity"]
status: research-study
implementation_tested: false
---

# Catalog identity remap without lost ownership

## Production failure

A creator reuploads an animation after correcting its owner permissions. An engineer uses the new Roblox asset number as the move's identity. Existing players appear to have lost the move, favorites no longer resolve, and replay records point at an unrelated version. The art change was legitimate; the mistake was treating a delivery address as the meaning of the player's entitlement.

This exercise separates semantic identity, authored revision, imported artifact, and platform delivery identity. It is especially important when Blender exports, Eclipse animation revisions, and VFX packages are rebuilt frequently. Good iteration should not force gameplay records to pretend that every corrected export is a new ability.

## Source evidence

David Marcelis's [Guerrilla publication on scaling tools for Horizon Forbidden West](https://www.guerrilla-games.com/read/scaling-tools-for-millions-of-assets-for-horizon-forbidden-west), dated May 2, 2023, describes a redesign separating resident metadata from streamed content. Only the publication abstract was reviewed here; its full presentation was not. [Roblox documents data-store namespace identity](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching) as including store, scope, and key. These facts motivate careful identity boundaries; the game catalog design below is original.

## Original SMASH adaptation

Assign a stable semantic key such as `hero.move.slot.variant`, chosen by the game's content model rather than by a filename. Store ownership against that key. Point a particular catalog revision to the animation, visual effects, audio, icons, and gameplay definition revisions it requires. A platform asset number is a delivery dependency, not the entitlement itself.

Keep immutable aliases for intentional renames. An alias records old semantic key, destination, reason, effective catalog revision, and whether ownership transfers automatically. Not all replacements should transfer: splitting one move into two requires a deliberate grant policy. Merge and split operations need explicit product decisions instead of a string-replace script.

Avoid resolving aliases indefinitely at runtime. Validate the alias graph for cycles and multiple competing destinations, then compile a bounded canonical mapping for the accepted catalog. Preserve the historical identifier in the migration receipt so a support investigation can explain why a player owns the new entry. Do not erase evidence simply because the current UI displays a friendlier name.

## Concrete exercise

Prepare a local catalog with a renamed move, a retired cosmetic, a replacement animation asset, and a character whose ability identifier was misspelled in an early build. Create fake profiles with each combination. Run a proposed catalog migration without accessing real data. Compare the ownership ledger before and after, including favorites, loadout slots, and unresolved historical references.

Expected behavior differs by case. A delivery-only animation replacement changes no ownership. A declared rename preserves ownership through one canonical destination. A retired item remains recorded with an explicit availability state. A genuinely unknown key remains unresolved and visible to diagnostics; it is not converted into the first vaguely similar entry.

Include a schema-independent semantic report: “owned A before; owns canonical B after because alias R17 applies.” This is more useful than a giant JSON diff. Report grants, removals, unresolved records, and content-only replacements separately. An unauthorized removal should fail the rehearsal even when total ownership count stays unchanged through an accidental compensating grant.

## Authoring and reference implications

For Blender and animation work, place the semantic key and revision in the export manifest, not merely in a filename. Bind a review image or motion report to the artifact hash it actually inspected. A beautiful screenshot from an earlier export cannot certify the newest mesh. Source identity, exported bytes, imported asset, and live dependency are distinct steps with separate evidence.

Have the authoring tool display references that will be affected by a change before it commits a new catalog revision. A renamed marker can invalidate a move definition even when the animation asset loads correctly. A replacement material can alter silhouette readability without changing a mesh identifier. Dependency checks should express these meaningful relationships instead of counting how many files were produced.

## Adversarial checks and acceptance

Test self-aliases, two-node cycles, long chains, case-only renames, duplicate canonical keys, a removed destination, and a migration repeated after partial interruption. Include a valid unknown future entry to verify preservation. Confirm that the compiled result is deterministic and that a catalog rollback can still explain newly encountered identities.

A pass requires exact ownership conservation under content-only replacements, declared outcomes for every rename or retirement, and traceable artifact identity for new exports. It does not require copying a professional studio's infrastructure. The transferable skill is knowing which identity each decision consumes and which evidence proves that relationship.

## Claude task prompt

“Trace one ability from ownership key through catalog revision, art revision, exported bytes, and platform assets. Show where identities are currently conflated. Build fake-profile rename, retirement, and reupload cases. Propose the smallest explicit mapping that preserves ownership and makes every unresolved reference visible.”

Related: [Mixed-version profiles](05%20Mixed-version%20profile%20migration%20with%20dual%20readers.md) · [Move compiler](04%20Compiling%20move%20definitions%20before%20play.md) · [Index](INDEX.md).
