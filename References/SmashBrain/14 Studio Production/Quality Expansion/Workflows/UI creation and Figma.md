---
title: UI creation and Figma
tags: [research, workflow, ui, figma, quality]
date: 2026-10-14
---
# UI creation and Figma

This is a production curriculum and design specification for future SMASH Universe work. It combines the 25 inspected UI studies in R076–R100 with current primary documentation and original project-specific recommendations. It is not a claim that those recommendations have been implemented or playtested. Start with the current [UI direction](../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md), then retrieve only the reference studies relevant to the task.

## 1. Define the decision before drawing the screen

A useful interface makes a decision easier. Before choosing a border, write the player's immediate question: which hero should I equip, how much health remains, why is this ability unavailable, what reward can I claim, or what will this purchase deliver? Each question suggests different information and a different time budget. A health bar is read during movement and combat. A collection page can support deliberate comparison. A settings page should explain choices without requiring the player to remember hidden consequences. Treating all three as the same decorative card produces attractive but inefficient screens.

Write a one-sentence task and a short success test. For hero selection: a player can identify the selected hero, distinguish owned from locked characters, understand the next action, and return to the match. For a quest: a player can identify the objective, current progress, reward, and claim state. For a purchase: a player can identify the exact item, currency, price, and delivery result. These tests should be answered by the visible design before motion, sound, or lighting are added.

Roblox's UI/UX guidance emphasizes prioritization, attention, visual language, conventions, and consistency. Use that as a concise framework, not a formula that forces every game into the same layout. The project's comic combat identity still matters. The framework helps decide where that identity supports comprehension and where it competes with it. [Roblox UI/UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design).

Separate player-facing information from implementation details. Players need a clear EQUIP state, not the name of the remote event used to equip. They need a cooldown reason, not a debugging label. Developer panels can expose timestamps, source versions, and measured values, but the combat HUD should speak in the player's vocabulary. This distinction is particularly important when an AI assistant generates both code and interface text in the same session.

## 2. Turn references into evidence

The reference library contains different evidence classes. Owner screenshots establish observed project problems or preferences. Creator portfolio images establish visual compositions, often with placeholder content. Trailer samples establish staged presentation, not necessarily ordinary gameplay. Official documentation establishes available features, subject to version and platform limits. Each note records its class so a future assistant does not treat a polished image as proof of functional interaction.

For a static image, record the original raster dimensions, source, capture or publication context, and what was visually inspected. Use the included coordinate grid when a placement needs measurement. If a preview was resized, do not report its coordinates as original pixels. If the original Figma file is unavailable, do not invent its padding variables, font metrics, opacity values, or layer hierarchy. Describe what is visible, then mark construction choices as proposals. Precision is useful only when its origin is clear.

Read a reference in four passes. First identify the dominant silhouette and broad value groups. Second trace the reading order from heading to content to action. Third inspect states, labels, and exceptions. Fourth identify what the image cannot prove. R091, for example, has a strong case-shop hierarchy but a selected navigation tab that disagrees with the content heading. R093 has tidy empty card frames but no evidence that real character content fits. R100 presents several dialog designs together without proving a live modal policy. Those observations are more valuable than simply calling the images premium.

Use references to extract decisions, not to collect surface motifs. A daily reward screen may teach how to emphasize the final reward. An emote wheel may teach how to separate quick access from collection browsing. A building interface may teach how to preserve the central world viewport. The correct adaptation can retain those lessons while changing colors, typography, content, and geometry to match SMASH Universe.

## 3. Preserve the project's visual language

The current direction is Inked Steel: charcoal surfaces, restrained gold structure, strong readable typography, and real Roblox character renders. Oswald Bold is the principal display language; Bangers belongs to selected comic callouts rather than every label. The existing owner-approved shadow specification is a small offset and soft blur, not a license to add heavy shadows to every nested element. Check the current direction note before editing because project decisions can supersede this research.

Keep rarity colors consistent with the project mapping: Common blue, Uncommon green, Rare purple, Legendary gold, Mythical red, and Special white. A source image may use a different rarity sequence. Borrowing that sequence would create contradictions across the collection, shop, reward, and inspection screens. Rarity should be expressed through a controlled indicator, border, label, or background accent. It should not wash out the character portrait or become the only way to distinguish important states.

Gold should establish hierarchy. If every edge, number, heading, and button is equally gold and equally bright, the accent loses its function. Reserve the strongest treatment for the current choice, the primary action, or the most important resource. Use neutral structure for secondary information. Test the page in grayscale to see whether the hierarchy survives without hue. This is an original project design test, not a claim that all references were authored that way.

Real Roblox renders need art direction. Choose a pose that reveals the face, signature equipment, and body proportions. Match lighting to the card background. Keep a consistent camera family while allowing different crops for unusually wide, tall, small, or caped characters. A portrait that works in Blender against gray can disappear against a charcoal card. Review the composite at normal gameplay size, not only at a large export resolution.

## 4. Establish semantic design tokens

Create tokens around purpose: surface/base, surface/raised, text/primary, text/secondary, border/quiet, focus/active, action/primary, status/danger, and rarity categories. Keep raw palette values in a separate base collection. A semantic token explains why a color exists and makes future adjustments safer. If the gold focus border needs more contrast, update its semantic token rather than searching for dozens of unrelated yellow values.

Define a small spacing scale and use it consistently for internal padding, row gaps, card gutters, and section separation. The scale is a project choice, not something recovered from a screenshot. Record the chosen values in Figma and the implementation handoff. Use larger gaps to separate different tasks and smaller gaps to group related information. A price should visually belong to its purchase action; a lock condition should belong to the locked item; a heading should not float between unrelated sections.

Typography tokens should distinguish screen title, section heading, item name, body explanation, numeric value, and compact caption. Avoid giving every label a unique font size simply to fit its current text. Test the longest real name and a plausible translated phrase. Keep numbers aligned where comparison matters. If a counter changes from two digits to six, the surrounding controls should remain stable.

Figma supports reusable variables and prototype actions that change string, number, color, and boolean state. Use them for a focused prototype when they make the behavior easier to test. They are not a substitute for the game's authoritative data or purchase logic. The account plan and feature availability should be checked in the current Figma environment before relying on advanced prototype features. [Figma prototype variables](https://help.figma.com/hc/en-us/articles/14506587589399-Use-variables-in-prototypes).

## 5. Build components around independent states

A hero card has several independent facts: selected for inspection, owned, equipped, newly acquired, and available in the current mode. Do not collapse all of them into one ambiguous state called active. A locked hero can still be selected for inspection. An owned hero can be unequipped. A selected hero can be unavailable in a particular mode. Modeling these distinctions prevents the common failure where a button says EQUIP for something the player does not own or says LOCKED for the item already being shown as available.

Create components for common structures: navigation item, hero card, stat row, ability tile, resource meter, quest row, price action, reward tile, dialog, toggle, dropdown, and notification. Each component should have a documented content contract. State what can change, what remains fixed, and what happens when content is missing. Use real sample data early. An empty frame is not a sufficient component test.

Figma variants organize related component states through properties and values. Use descriptive properties such as size and interaction state. Use text, boolean, and instance-swap properties where appropriate rather than multiplying variants for every possible content combination. Large component sets have a cost, so keep the system understandable. [Figma variants](https://help.figma.com/hc/en-us/articles/360056440594-Create-and-use-variants), [component properties](https://help.figma.com/hc/en-us/articles/5579474826519-Explore-component-properties).

Make the state sheet reviewable. Show default, focused, pressed, disabled, loading, success, and error states for consequential controls. For a quest, show incomplete, complete but unclaimed, claiming, claimed, and unavailable. For a purchase, show affordable, insufficient funds, pending, completed, and rejected. A future assistant should be able to implement the state model from the sheet without inventing what happens between the attractive screenshots.

## 6. Use layout rules instead of accidental coordinates

Auto layout is useful for repeated rows, card interiors, navigation groups, and content that grows. Decide deliberately whether a region hugs its content, fills available space, or uses a fixed dimension. Set minimums and maximums where the content needs protection. Wrapping can help a toolbar or tag group, but it should not unexpectedly reorder the player's primary actions. [Figma auto layout](https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma).

Some elements need deliberate absolute placement: a portrait extending beyond a card, a decorative corner, or an overlapping title plaque. Keep those exceptions inside a stable component rather than using absolute positioning for the entire page. The layout should survive a longer name, a missing icon, or a narrower viewport. If an exception cannot survive those cases, it needs a documented alternate state.

Responsive design changes priorities and arrangement. R095 and R096 show the same building concept with a desktop side toolbar and a mobile top toolbar. The useful lesson is reorganization. Uniformly shrinking a complex desktop page usually produces unreadable text and small targets. A hero grid may change column count; a two-pane inspection page may become a list followed by details; a radial wheel may reduce its simultaneous slots. Preserve the task and terminology across devices even when the composition changes.

Roblox provides automatic sizing and size, text-size, and aspect-ratio constraints. These tools help maintain readable bounds and prevent portrait distortion, but interacting constraints can override a layout's intended size. Test the actual combination in Studio rather than assuming it behaves exactly like Figma. Use constraints to protect important content, not to force every screen into a single aspect ratio. [Roblox size modifiers and constraints](https://create.roblox.com/docs/ui/size-modifiers).

## 7. Author textures and borders for their real use

Figma is suitable for controlled vector shapes, borders, icons, graphic gradients, panel decoration, and some flat texture elements. It is not a replacement for Blender UV work, skinning, or three-dimensional material validation. For a patterned panel texture, define whether it repeats, stretches, or stays fixed. For an icon, define its intended display size and stroke weight. For a character render, preserve the source model and camera information separately from the UI composition.

Export transparent assets with clean edges and sufficient padding for the intended effect. Inspect them over both light and dark backgrounds. A halo caused by a mismatched matte can look acceptable on the export canvas and fail inside the game. Keep a naming convention that identifies purpose and version. Avoid baking labels or numbers into decorative textures when those values need localization or runtime updates.

Nine-slice scaling preserves corners while stretching appropriate edges and the center. It is useful for custom bordered panels whose dimensions vary with content. Choose slice boundaries through straight, repeatable regions rather than across a decorative corner or changing gradient feature. Test very wide, tall, and minimum-size cases. Nine-slice is not a universal solution for every slanted shape. [Roblox nine-slice design](https://create.roblox.com/docs/ui/9-slice).

Keep the exported asset and its implementation contract together: original dimensions, intended display range, transparent padding, slice settings if used, color treatment, and whether tinting is allowed. A future developer should not have to guess whether a gold frame is supposed to be tinted white or stretched nonuniformly. Retain editable Figma layers so a change to border thickness does not require redrawing the whole image from a screenshot.

## 8. Shape-correct meters and damage feedback

The supplied health-bar screenshot in R080 shows the core problem clearly: a rectangular fill sits inside a slanted gold outline. The visual mismatch is a geometry issue before it is a gradient issue. Define one interior silhouette and use it consistently for the empty track, current value, delayed damage layer, and any highlight. At full health, the fill should follow the intended inner edge without entering the gold border. At very low health, it should remain clean rather than turning into a disconnected rectangle.

Choose the partial-fill rule explicitly. One option reveals a fixed shaped silhouette with a vertical progress boundary. Another preserves a slanted moving edge. Both can be coherent, but they are different designs. A stretched image can change the apparent slant and border thickness; a rectangular clipping container does not automatically become an arbitrary polygon mask. Prototype the selected construction in the current Roblox UI system and inspect 0%, 1%, 10%, 50%, 99%, and 100%. Do not promise that a Figma mask transfers directly to Roblox. [GuiObject reference](https://create.roblox.com/docs/reference/engine/classes/GuiObject).

For a simple parallelogram specification, define the left boundary as a function of vertical position and move the fill boundary proportionally between the left and right interior edges. This mathematical description is useful for authoring the shape consistently, even if the final implementation uses a small set of image pieces. The number shown in text must still represent the real health ratio. Decorative geometry should not make a nearly empty bar look half full.

Use a controlled vertical gradient that gives the fill depth without hiding its identity. A brighter upper region and darker lower region can work, but test the numeric label over both. The gradient should not be so strong that the bottom appears inactive. UIGradient is a color and transparency treatment for its supported parent UI object; it does not affect descendant UI objects or solve shape construction by itself. [UIGradient reference](https://create.roblox.com/docs/reference/engine/classes/UIGradient).

For damage feedback, maintain an immediate current-health layer and a delayed red loss layer. When health drops, update the authoritative visible value promptly, briefly expose the lost amount in red, then slide that red layer toward the new value. If another hit arrives during the slide, continue from the current displayed state rather than restarting from an obsolete maximum. Healing should have a distinct policy so the red trail never implies additional damage. Respawn, maximum-health changes, death, and character swaps must reset the presentation coherently. These are design requirements; no live bar was changed by this research.

## 9. Motion should communicate state

Assign a purpose to each UI movement. Selection motion confirms focus. A reward reveal establishes arrival and ownership. A damage trail explains the amount just lost. A menu transition establishes a change of context. Decorative motion that does not serve one of these purposes should be restrained, especially around combat information. More movement does not automatically feel more polished; it can make the interface harder to read and less responsive.

Keep input response immediate. A button can acknowledge activation before a longer server result arrives. Distinguish that acknowledgment from success. A pending purchase may show progress, but it should not play the completed reward celebration until completion is confirmed. Cancel or close actions should not wait through an unskippable decorative animation. If a new state arrives during a transition, define whether the current motion retargets, finishes, or is canceled.

Use a motion specification with start state, end state, trigger, duration range, easing intent, interruption behavior, sound cue, and reduced-motion alternative. The duration is a proposed design value until tested. Avoid claiming exact timing from a static image. For video references, use inspected timestamps and be clear when only sampled frames were reviewed. A camera-like UI movement should not induce the same intensity as an ultimate cutscene merely to open settings.

In a prototype, test rapid repeated input, opening and closing during loading, switching tabs mid-transition, and resizing while a panel is moving. The interface should converge on the latest valid state. Animation is a presentation layer over the state model, not a second independent source of truth. This principle prevents ghost panels, stale labels, double submissions, and controls that appear enabled before they can act.

## 10. Accessibility belongs in the first component pass

Use readable text, sufficient contrast, and redundant signals. A locked state should have a label or icon as well as a muted color. A hit confirmation should not depend only on sound. A selected item should not depend only on a subtle hue difference. Test the UI over the brightest and darkest environments in the game. A translucent panel that works over a gray mockup can fail over fire, sky, or a white building.

Current Roblox accessibility documentation exposes preferences for transparency, text size, and reduced motion. It also notes that TextScaled does not respond to PreferredTextSize in the same way as ordinary text, and that automatic sizing can help accommodate larger text. Read the current API behavior before implementing preference handling. Keep project flash reduction separate from motion reduction: a fade can still be an intense flash. [Roblox accessibility guidelines](https://create.roblox.com/docs/production/publishing/accessibility).

Prototype enlarged text before finalizing panel dimensions. Let explanatory copy wrap where reading matters, and preserve minimum target sizes. Avoid treating truncation as the default solution for essential instructions. A short visual label can be accompanied by a longer accessible description or focused detail view. Make controller focus visible and predictable. The focus path should follow the information hierarchy, not the accidental order in which objects were created.

Subtitles for cutscenes need their own layout and timing rules. Reserve space for two readable lines, identify speakers when necessary, and avoid covering faces or critical action. Use concise original dialogue or licensed script material, with timing based on the actual line recording. Do not make subtitles animate so aggressively that they are harder to read. A dramatic font may suit a title card, while dialogue benefits from a calmer readable treatment.

## 11. Handoff must preserve meaning

A useful handoff includes the editable Figma file, component names, token mappings, state sheet, responsive rules, exported assets, and a short interaction contract. It should identify which text is real, which is placeholder, and which data comes from the server. Mark historical screenshots as historical. The source shop images in this library include old prices, odds, and labels; they must not silently overwrite current game data.

Map components to the actual Roblox implementation pattern only after inspecting the current code. Some projects use direct instances, others a reactive UI library, and others mixed approaches. Do not introduce a new framework merely because a reference mentions one. Roblox now documents universal styling through stylesheets; evaluate it against the existing implementation and Studio version before adopting it. [Roblox UI styling](https://create.roblox.com/docs/ui/styling).

Input should be designed for mouse, touch, and controller. Roblox's GuiButton Activated event provides a cross-input activation surface, but the rest of the focus and navigation behavior still needs deliberate construction. A button's visual state and its actual interactivity must agree. A disabled-looking purchase control should not remain clickable through an invisible overlay, and a focused controller button should not disappear behind a scroll boundary. [GuiButton reference](https://create.roblox.com/docs/reference/engine/classes/GuiButton).

Keep a small implementation comparison sheet. For each important state, capture the Figma target and the actual Studio result at the same viewport size. Compare border geometry, text wrapping, icon alignment, portrait crop, and action hierarchy. Do not use a single screenshot to certify all sizes. Fix root layout rules when several screens drift in the same way, instead of adding isolated offsets to each instance.

## 12. Test complete tasks in gameplay

Studio's testing modes support client/server playtests, multiple clients, device simulation, and network simulation. Use the appropriate mode for the question being tested. A static editor preview cannot prove that inventory state replicates correctly or that a menu restores controls after a respawn. [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes).

For the HUD, test damage, healing, maximum-health changes, rapid ability use, death, respawn, character swap, and a late network update. For menus, test opening during movement, closing with each input method, a failed data load, a long list, and a missing image. For a purchase or reward, test the entire result path and confirm the displayed ownership agrees with the authoritative inventory. Record which cases were executed and which remain proposals.

Test under representative visual stress. A health label should remain legible while a bright VFX burst occurs behind it. A hit marker should be visible without covering the target's whole body. A quest notification should not collide with the match countdown or bottom navigation. R082–R085 show why overlays need shared space rules rather than independently chosen positions. Establish reserved regions and priorities for simultaneous messages.

Measure performance when the UI contains many previews, animated gradients, or large images. First identify whether the bottleneck is frame time, memory, or load time, then inspect the appropriate profiler data. Do not blame the number of UI objects alone without evidence. A few expensive previews can matter more than many simple labels. [Roblox performance diagnosis](https://create.roblox.com/docs/performance-optimization/identify).

## 13. Practice sequence for future agents

Exercise one is a state-complete hero card. Use four very different real character renders and implement owned, locked, selected, equipped, and unavailable states in a Figma prototype. The exercise passes when the states are distinguishable without explanation, long names fit, and the selected portrait remains recognizable on a narrow screen. Use R081, R082, R092, R093, and R098 as comparison material.

Exercise two is the shape-correct health and ultimate meter. Produce the full percentage sweep, a repeated-hit sequence, healing, and respawn behavior. Show the proposed red damage trail and a reduced-motion alternative. The exercise passes when every layer follows the same interior geometry and the real current value remains unambiguous. Use R079 and R080, then validate the eventual implementation in gameplay.

Exercise three is a small shop flow with real product data. Include browsing, details, currency choice, pending, success, insufficient funds, and failure. The exercise passes when a user can explain what is being purchased and where it arrives. Use R078, R083, R089, R090, and R091. Do not copy their placeholder prices, probability tables, or historical offers.

Exercise four is a settings page with actual stateful controls. Include camera shake, flash reduction, effect detail, text behavior, and separate audio groups only where those features exist. The exercise passes when changing a control produces the stated result, survives reopening, and has a sensible controller path. Use R085 and the official accessibility guidance, then test during combat and a cinematic.

Exercise five is a collection-plus-quick-access system using R094. Show assignment, preview, search, filtering, favorites, pages, and cancellation. The exercise passes when browsing never accidentally activates an emote and a player can predict the selected action before confirming it. This exercise trains interaction reasoning rather than just radial geometry.

## 14. Review and record the result

Review in the order of task clarity, state correctness, readability, input behavior, responsive layout, visual finish, motion, and performance. Fix the earliest failing layer first. A beautifully eased animation cannot compensate for a button with the wrong action label. A detailed texture cannot repair a health fill that ignores its frame. A premium portrait cannot explain an unspecified lock condition.

The final implementation report should identify what changed, what was tested in actual gameplay, what remains uncertain, and where the editable source lives. Store screenshots only when they demonstrate a meaningful state or a before-and-after result. Preserve the approved baseline and do not treat this research as authorization to reapply reverted animation or UI changes. The library is designed to make future work more accurate and efficient, not to replace the owner's current instructions.

Related: [Quality expansion](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/INDEX.md), [Reference index](../../../90%20Research%20Archive/Campaigns/Quality%20Expansion/Reference%20index.md), [Tooling and plugins](Tooling%20and%20plugins.md), [VFX and modeling](VFX%20and%20modeling%20quality.md), [Animation principles](Animation%20principles%20and%20Blender%20quality.md).
