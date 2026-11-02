---
title: Combat UI quality within approved art direction
tags: [research, prompts, ui, figma, quality]
date: 2026-10-15
---

# Combat UI quality within approved art direction

Related: [Research index](../INDEX.md) · [Inked Steel direction](../../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md) · [Menus and UI](../../../../11%20UI%20and%20UX/SMASH%20Production/Menus%20and%20UI.md) · [Arena footage study](../Studies/Arena%20footage%20and%20combat%20information.md)

## Scope before use

This is a reusable future-task prompt. Saving it in the vault does not authorize a UI rewrite, a new Figma file, live Studio edits or publishing. Apply only the part the user requests. Existing approved chrome, controls, layouts and behavior remain the baseline. The current vault contains historical screenshots and notes; inspect current code and gameplay when implementation is actually requested.

## Prompt

Improve the specified SMASH Universe interface problem while preserving the approved Inked Steel direction. Treat polish as the agreement between information, interaction, artwork and timing. Keep the existing hex navigation, slanted meters, charcoal and gold family, ability-card silhouette and established typography unless the user explicitly changes them. Make the required improvement concrete enough to compare with the current interface.

Begin by naming the user's practical problem. Examples include a cooldown becoming unreadable over an effect, a panel overlapping the navigation, an equip action looking like a purchase, or a health display disagreeing with actual health. Do not assume the problem is a lack of decoration. Identify the information the player needs and the moment when they need it. Preserve the correct parts of the interface while addressing the specific failure.

Read the relevant vault direction and current implementation once. Record what is verified, what comes only from a historical note and what still needs a gameplay check. Avoid rescanning the entire vault. Do not replace current scripts with old exports. If a note and live behavior disagree, use the live behavior as evidence of the present state while preserving the owner's explicit preferences.

### Define the component's state model

For the affected component, list the states that actually exist. An ability card may need ready, active, cooling down and temporarily unavailable states. A shop item may need owned, equipped, purchasable and transaction-pending states. A scoreboard needs open, closing and hidden states. Do not add every state to every component. The state list must describe the existing product and the authorized change.

For each state, specify the label, icon, value, enabled interaction and transition. State which system owns the truth. A client animation should display authoritative health or ability state; it should not invent a new gameplay value. If an animation is interrupted by a newer update, the visual state must settle to the newest truth. A beautifully eased stale value is still an incorrect interface.

Keep semantic roles stable. Gold can signal the project's premium visual identity without making every action appear to spend currency. Use wording and state treatment to distinguish purchase from equip. Color should reinforce meaning rather than carry it alone. Do not create additional counters or badges simply to fill empty space.

### Use Figma for the actual design question

When a design change is authorized, work in the existing relevant Figma structure where practical. Preserve reusable components and meaningful names. Create only the states required to explain the change. Show normal, stressed and edge cases, such as a long hero name, a nearly empty meter, a short viewport or several rewards at once. A pristine default frame is not enough to specify behavior.

Keep texture away from critical text. Use the approved soft shadow direction and material treatment rather than adding a new unrelated visual language. Inspect at intended output scale. A tiny bevel that looks convincing at 400% zoom may add noise or disappear in the actual HUD. Export reusable artwork at suitable sizes and preserve slicing where required so corners do not stretch.

Do not treat Figma as the source of three-dimensional material physics. It can author interface chrome, icons, graphic textures and diagrams; the runtime still needs an appropriate image, layout and interaction implementation. If a map sign or flat graphic is part of the authorized task, specify how it will be viewed in the game and how much text remains readable at that distance.

### Protect safe areas and composition

Check the interface against the actual screen-safe region and the game's own reserved areas. The top bar, device cutouts, bottom navigation, subtitles and touch controls can all compete for space. Do not fix overlap by hard-coding an offset that works only on the current monitor. Preserve a coherent relationship between containers and content, then test the supported shapes of screen.

The official Roblox ScreenGui documentation distinguishes safe-area insets from display ordering and warns that ignoring insets can place important content behind device or core UI obstructions. Use the current API contract when implementing, rather than assuming one boolean solves every layout problem. [ScreenGui documentation](https://create.roblox.com/docs/reference/engine/classes/ScreenGui). This is a verified API reference, not evidence that the current SMASH GUI is configured incorrectly.

Separate noninteractive full-screen decoration from essential controls when their inset requirements differ. Keep subtitles readable and avoid placing a critical button in the same region as a transient cinematic caption. Review top-bar changes and focus transitions. Do not disable useful platform behavior merely to make one screenshot cleaner.

### Motion should explain a change

Use motion to direct attention to a changed state, not to keep every widget active all the time. A short selected-state movement can establish focus. A delayed damage trail can explain recent loss while the current-health fill remains truthful. A notification can enter, hold and leave without pushing the combat frame into constant motion. Preserve existing approved timings unless the problem specifically requires changing them.

Define interruption behavior. If a reward arrives while another is leaving, decide whether to queue, merge or replace it. If the menu closes midway through a transition, all input blockers and temporary objects must reach the correct final state. If the player loses window focus while holding TAB, the scoreboard should follow the established close behavior. Do not add another animation controller that competes with the existing one.

### Test the interface in combat context

Use actual gameplay for final verification. Inspect the interface over bright Metropolis stone, dark Gotham walls and representative VFX. Include a crowded fight if the affected element appears there. Test the state transition, not just a still screenshot. A ready indicator must remain readable when it becomes ready during movement; a health change must remain coherent under rapid hits; a subtitle must fit during the intended camera framing.

For layout, use appropriate viewport simulation and actual target devices where available. For performance, measure on the real target hardware. Roblox explicitly notes that Studio's device emulator is useful for aspect ratio and controls but does not provide accurate device memory behavior. [Design for performance](https://create.roblox.com/docs/performance-optimization/design). Do not report mobile performance as verified from desktop emulation alone.

Compare the proposed result with the approved baseline under matching conditions. Report the specific improvement, any regression, the conditions tested and remaining limitations. Avoid broad claims such as “zero bugs” or “fully optimized” without a defined test scope. The intended standard is a clear, responsive interface with no known blocking defects in the cases actually checked.

### Deliver a reviewable result

Provide the relevant design states, implementation changes when authorized, and a concise evidence record. Keep screenshots focused on the changed behavior rather than generating a large gallery of unchanged screens. Record completed work in the relevant vault note and preserve rollback information. Use the requested report structure when applicable: FIXED, IMPROVED, TESTED, FOUND and NEXT.

Do not ask whether to continue after every minor adjustment. Resolve routine choices within the authorized scope. Ask only when an important creative decision or missing input prevents a reliable result. Do not spawn subagents merely because this prompt is long; use them only when the current task or applicable instructions explicitly authorize them, and assign distinct responsibilities with one integration owner.

The final interface should feel intentionally made for SMASH Universe. Its quality comes from correct information, stable behavior and a consistent visual identity, with artwork and motion serving those goals.
