from author import add

add(45,'Author tactile sound families by object action and surface',['S44','S45'],r'''
## Primary anchors

Foley artist Ella van Dyck describes recording and editing pickup/placement variations and experimenting with room tone for Unpacking. Witch Beam's production post separately discusses object sounds across surfaces and links deeper demonstrations. Both bodies were read. The linked videos, TikTok and audio were not reviewed; no audible quality claim is made. [Artist account](https://ellavandyck.com/portfolio/unpacking/) · [Studio account](https://witchbeam.com.au/2022/07/28/taking-a-deep-dive-into-unpackings-sound-design/).

## Original production problem

A tactile interaction becomes convincing through the relationship among the object, action, contacted surface and surrounding space. Selecting a generic pleasant click for every pickup may confirm input but fail to communicate weight or material. Recording a unique sound for every possible combination may become expensive to author and difficult to maintain. The production task is to preserve meaningful distinctions with a manageable family structure.

Create a proposed matrix with object family, action, surface family, contact character and context. Begin with differences the player can plausibly notice or use. A soft object placed on a hard shelf may need a different response from a metal object on that shelf, while two visually different objects might share an appropriate family. Do not assume visual uniqueness requires unique audio.

## A hypothetical cozy-room exercise

Choose a book, a ceramic cup and a cloth bag, with a desk and a padded seat. Define pickup and placement for each. Before producing sounds, describe the intended character in plain terms: soft contact, rigid contact, loose contents, restrained weight or a small secondary rattle. These are authoring hypotheses, not statements about the real objects' measured acoustics.

Prepare a small candidate set and a listening plan. Compare the action with the matching visual, the sound alone and the same object on a different surface. Ask whether the sound suggests the intended interaction and whether it implies a stronger impact than the image shows. Record actual observations rather than calling every detailed sound realistic.

Include rapid repeated placement and a quiet pause afterward. A short secondary detail can become intrusive when repeated frequently, and a long tail may obscure the next action. Evaluate the repeated experience as well as the isolated favorite take. No candidate audio was created or listened to in this research session.

## Variation needs boundaries

Variation should reduce mechanical sameness while preserving the family identity. If one variation sounds dramatically heavier or louder, it may imply a different action or object state. Define what may vary and what should remain stable. The useful range is an artistic and contextual judgment that requires listening, not a universal random-pitch recipe.

Separate meaningful secondary motion from decoration. A container with loose contents might justify a settling detail, while adding the same rattle to every object would weaken material identity. A surface response should also match the contact event rather than continue as if the object is still moving after it has settled.

For SMASH, transfer this reasoning to physical props, equipment handling, footsteps and contact families where appropriate. Do not replace approved movement or inflate every hit into a heavier event. A character's weight and action should govern the proposal, and the existing rejection of excessive impact remains relevant. This note does not authorize new raw asset packs or live audio changes.

## Production records and fallback behavior

Each family should carry a clear name, intended event, allowed surface contexts, variation notes and known exclusions. Keep the original recording or source provenance where applicable. A sound designer should be able to trace why a file exists and which interaction depends on it, rather than infer meaning from an opaque filename.

Specify an intentional fallback for missing combinations. The fallback may be a broader family or no decorative layer, depending on the interaction contract. It should not quietly substitute a loud unrelated effect. Test the fallback with the same visual and gameplay context; silence can be a defect or a valid choice, but it should not be accidental.

## Failure signatures and acceptance

- **Surface amnesia:** every placement sounds identical despite a meaningful contact change.
- **Variation changes meaning:** one random take implies a break, hit or different weight.
- **Tail outlives action:** a settling sound continues beyond the visible object's rest without intention.
- **Inventory without purpose:** hundreds of files exist but their event and family roles are unclear.

Accept the family specification when the distinctions, variation limits and fallbacks are explicit. Audio acceptance requires actual listening with the delivered visuals and relevant repetitions. File count is not a quality measure.

**Claude exercise:** “Build a minimal sound-family matrix for these supplied objects and actions. Explain which distinctions matter, which can share a family and where a fallback is acceptable. Name one listening comparison for weight and one for repetition. Do not claim quality for files you have not heard.”
''',[5,10,15,22,37,42])

add(46,'Test accessibility settings as combined interaction states',['S42','C02','S47','S48'],r'''
## Evidence and limits

Pentiment's official feature account provides a concrete set of reading and presentation options. Separately, a Factorio community post reports clipped information at a preferred enlarged UI scale; visible replies suggest workarounds. The post and selected replies were read, but its image, game, reported fix and version were not verified. It is an anecdotal failure scenario, not prevalence evidence. [Official precedent](https://pentiment.obsidian.net/) · [Unverified community report](https://www.reddit.com/r/factorio/comments/1unr0bc/using_ui_at_175_cuts_off_building_production/).

Wube's staff release note documents scrolling for tall docked tooltips; it does not verify that reporter's configuration. Microsoft's XAG101 calls for scaled text to retain content and function. Neither establishes compliance or authorizes changing SMASH's protected settings. [Staff record](https://forums.factorio.com/viewtopic.php?t=128050) · [Professional guidance](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101).

## Original production problem

An option can work in isolation and fail when combined with another supported setting. Larger text may expose clipping; instant dialogue may interact with narration; reduced motion may remove the only visible acknowledgement. Counting settings is therefore a poor substitute for checking the player actions those settings are supposed to support.

Create a proposed state matrix around actual interactions rather than every mathematical combination. Select representative settings that affect reading, timing, input and motion, then choose the places where their effects overlap. Prioritize combinations that share a layout, a state transition or an important cue. This is a risk-based review plan, not a claim that a small matrix proves universal accessibility.

## A hypothetical configuration test

Consider a narrative game with larger text, instant dialogue and an optional narration mode. The player opens a choice, changes a setting, returns to the choice and selects an answer. Review whether the full option remains visible, focus stays on the intended item, narration reflects the current state and the selection occurs only when deliberately committed.

Now introduce a long localized line and a narrow display. The correct response is not automatically to shrink the text until it fits. The setting exists because the player needs a particular presentation. Explore appropriate wrapping, scrolling, content ordering or another approved layout response, then test whether the essential decision remains reachable and understandable.

For SMASH, retain Theme089, the protected combat-label sizes and plain white voice subtitles without a background. This study does not authorize changing them. If a review exposes a conflict with an owner-approved value, document the exact failing state and a bounded proposal for the owner rather than silently replacing the design system.

## Setting lifecycle matters

Review entering the options screen, previewing a change, applying it, leaving the screen and returning later. A value displayed as enabled should match the actual active behavior. If a change takes effect later, communicate that clearly. Do not claim persistence or cross-device synchronization unless the current implementation has been inspected and tested.

Include cancellation and restoration. A player should not lose their working configuration because an experiment was difficult to undo. The restore path must itself remain usable under the settings being changed. A reset control hidden by the very layout problem it should fix is a particularly important failure case.

Changes during active content deserve a separate contract. Switching a reading option while text is revealing may require restarting, completing or preserving the current line. Each choice can be coherent, but an undefined combination can produce duplicate narration, skipped content or a mismatched focus state. These remain proposed test cases until actually exercised.

## Use community reports carefully

The Factorio report supplies a concrete question: can a preferred readable scale also expose all needed information? It does not establish how often that problem occurs, whether it exists in the current version, or whether suggested workarounds are suitable for every device. The staff record corroborates the historical scrolling feature, not resolution of this person's particular situation. Retain the distinction between a documented capability and a verified fix.

A useful follow-up would reproduce the specific state in an authorized environment and compare it with the documented settings behavior. If reproduction fails, record the version and conditions rather than declaring the person wrong. If it succeeds, separate the direct defect from any larger claim about the product's accessibility.

## Failure signatures and acceptance

- **Option-count approval:** the checklist passes because features exist, without evaluating a complete action.
- **Readable but unreachable:** the player can read text yet cannot expose or select the needed control.
- **State mismatch:** the setting label and actual behavior disagree after navigation or reload.
- **Unusable recovery:** the configuration cannot be restored through an accessible path.

Accept the test plan when each selected combination is justified by a real interaction risk and has an observable expected outcome. Product acceptance requires appropriate device, rendering, interaction and user evidence. No configuration, player test or live game was changed here.

**Claude exercise:** “Choose a small, justified set of combined settings cases for this interaction. Trace focus, content, acknowledgement, application and restoration. Separate a reproduced defect from an unverified report, and preserve all owner-approved values while proposing the next bounded check.”
''',[9,11,21,27,28,37,39,43])
