---
title: "Loadout callouts and progressive disclosure"
tags: [research, ui, reference-study]
date: 2026-10-15
---

# Loadout callouts and progressive disclosure

Related: [Research index](../INDEX.md) · [Evidence ledger](../Records/session6_samples.json) · [Approved UI direction](../../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md)

## Reference and evidence

Reference: [BuiltToWreck — Sci-fi FPS Loadout](https://www.youtube.com/watch?v=PD8xea5ZWEg). [Local video](../Media/Tutorials/PD8xea5ZWEg.mp4), [overview](../Evidence/PD8xea5ZWEg-s6-overview-sheet.jpg), [callout transition](../Evidence/PD8xea5ZWEg-s6-callout-transition-sheet.jpg). Thirty-two timestamps were visually inspected. Sixteen concentrate on the interval from 4.0 to 5.5 seconds, and a larger individual sample was inspected for the callout's content hierarchy. The available evidence is a portfolio presentation, not a shipped game's attachment system or a verified tutorial. No source code, Figma file, input trace, audio, or continuous playback was reviewed.

The interface uses a dark background with a large blue holographic weapon across the center and right. A wireframe box and small cross-shaped marks establish a technical inspection space. A left column contains stacked component categories, each with a title, a selected item description, and a simple icon. The large object remains the center of attention while a more detailed information card appears near the currently indicated part. This creates an understandable relationship between a menu choice and a physical region on the model.

## What changes in the targeted sequence

At approximately 4.0–4.2 seconds, the detail card corresponds to the upper aiming component. Around 4.3 seconds, that card is partly moving beyond the right edge of the captured image. Several samples then show the object and leader line without the previous card occupying its settled position. Near 4.7 seconds, the next card begins to enter; by approximately 4.8 seconds, a card associated with the front attachment is visible in the lower-right region. A circular target marker sits near the indicated point on the weapon, connected by a thin line to the card.

The enlarged sample shows a hierarchy within that card: a larger component heading, an item name, two labeled measures, and a level/progress area. The selected left-hand category has stronger local emphasis than the others. The dominant palette stays narrow, with blue and white against near-black. Small geometric marks decorate the empty regions without becoming new controls. During the sampled transition, some content crosses the viewport boundary; this can be an intentional exit animation. It is not sufficient evidence of persistent clipping in the settled interface.

The cursor appears in different positions across the sequence, but the samples do not establish whether a hover, click, keyboard focus, or another event drives the change. Describe this as a selection-associated callout rather than asserting a particular input trigger. Likewise, the holographic object could be produced by several rendering approaches. The study does not infer a specific shader, viewport implementation, or custom material pipeline simply because the result looks technical.

## Why progressive disclosure helps

The visible arrangement separates overview from detail. The left column answers which part is being inspected, the central model answers where that part belongs, and the callout answers what information is relevant now. The interface does not place a full paragraph beside every part at once. That restraint makes the relationship between selection and detail easier to follow. A leader line is useful because it carries a specific association, not because thin lines automatically make an interface futuristic.

The card's position also creates a possible weakness: information near the right boundary needs enough room to remain readable at narrower aspect ratios. A line can cross the object or other text if the selected attachment moves behind the model. A robust implementation needs rules for occlusion, boundary avoidance, and line routing. Those rules cannot be verified from this short showcase. They should be written before reproducing its appearance in a production game.

## SMASH adaptation without inventing new systems

Use this reference to improve an existing character or ability inspection view, not to add firearm attachment mechanics to an arena fighter. An ability card could highlight the relevant hand, weapon, or emitter on a character preview while a short explanation appears in a stable reading area. For Optimus, an ion-blaster explanation might identify the existing weapon assembly. For Green Lantern, a ring indicator might clarify the source of a construct. The content should describe actual approved abilities and avoid inventing upgrades, damage modifiers, or purchasing systems.

The Inked Steel UI remains the visual baseline. Keep the approved category colors and title style. A technical blue inspection layer can be a character-specific accent inside the existing composition, while the navigation and ownership controls remain familiar. Do not confuse a decorative performance meter with an actual gameplay statistic. If a visual bar represents damage, range, or cooldown, its scale and source must be defined. If the value is unknown, omit the bar rather than inventing a confident-looking number.

## Proposed state and camera contract

Represent selected item identity separately from its animated callout. The current selection should immediately determine the intended model target and text data. The animation can then move or fade the visible card toward that state. If the player rapidly selects three items, obsolete cards must not finish their transitions and overwrite the last choice. A single owner should control the visible detail panel, with cancellation or replacement behavior that can be tested deterministically. This is a proposed architecture, not a recovered implementation from the video.

Define an anchor on the inspected model and a safe screen-space region for the text. The connector should terminate at the card boundary rather than crossing through its labels. If the target is behind the model or outside the display, use a clear fallback such as a stable side panel with a compact direction marker. Never spin the character automatically until an inconvenient target becomes visible while the user is trying to read. Camera motion should support inspection and stop reliably when input or selection changes.

For motion design, preserve the model as a stable visual reference during ordinary category changes. Let the callout update with a brief directional transition while the object moves only when a different view is actually useful. Too much independent camera rotation, object spin, card bounce, connector movement, and background shimmer would create competing focal points. The reference's narrow palette and persistent central silhouette offer a useful constraint: the selected information should be the new event, while most of the screen remains understandable.

## Figma specification and implementation boundaries

In a future Figma pass, show the widest and narrowest supported layouts, a long description, no selection, loading content, and an unavailable item. Use a fixed reading area where necessary instead of shrinking a detailed card into unreadable text. Auto layout supports content-responsive frames and arrangements, but its resizing modes still require deliberate choices about what grows, wraps, or stays fixed. [Figma auto layout guide](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma). The proposed screen states are original requirements and have not been implemented here.

Roblox's current styling system supports reusable styling rules and state-related selectors. Consider compatibility with the existing Theme 089 architecture before any future migration; a research note is not permission to replace it. [Roblox UI styling](https://create.roblox.com/docs/ui/styling). The useful handoff is a set of named visual states and layout rules that can be mapped to the actual project, not a demand to adopt every available feature.

## Acceptance questions

Can the player match the selected ability to its model anchor without following a line through unrelated controls? Does the latest selection remain correct after rapid input? Is all text inside the safe area after changing resolution? Can controller focus reach every category and return predictably? Does closing inspection restore the previous camera and input state? Does an unavailable preview show an honest fallback instead of an empty glowing box? Test these together before refining secondary decoration. The source demonstrates attractive information staging; production polish requires accurate data, stable state ownership, and reliable exits.
