---
title: Modal interfaces and focus recovery
date: 2026-10-24
tags: [smash, professional-library, ui, controller, accessibility]
type: applied-study
implementation: false
---

# Modal interfaces and focus recovery

Evidence context: [Microsoft XAG 117](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117) (primary accessibility guideline text); [Capcom Street Fighter 6 production account](https://www.capcom.co.jp/ir/english/data/pdf/annual/2023/annual_2023_teach.pdf) (previously read primary report text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

An interface can be attractive and still lose the player's place. Settings, confirmation dialogs, hero details, and pause screens may create layers of interaction that require clear focus ownership. The production task is to define where input goes, how the player backs out, and where focus returns. This study proposes a state review while preserving the approved visual theme and protected text sizes.

Draw the modal stack for a common task. For example, the player opens hero details, enters a settings panel, changes an option, and closes it. Record the active layer, default focus, available back action, and return target at each step. Do not assume a mouse click path proves controller or keyboard behavior. The same semantic task should have an understandable route through supported input methods.

For a hypothetical controller user inspecting an ability, the details panel should not leave focus on a hidden button behind it. Closing the panel should return to a sensible location, ideally related to the action that opened it. If the underlying list changes while the panel is open, define the fallback. A missing item should not leave navigation trapped or send activation to an unrelated control.

Review interruption cases. A respawn, match transition, disconnect notice, or input-device change can occur while a modal is open. Decide which layers close, which persist, and how gameplay input resumes. Do not allow a confirmation button to trigger an ability beneath the interface accidentally. The exact implementation must be inspected; this note supplies questions and acceptance evidence, not a tested focus manager.

Motion and background activity can also interfere with reading. Apply optional presentation controls where appropriate without treating every game movement as removable. Keep the active layer visually understandable through hierarchy and context. Do not solve focus ambiguity by adding more animation or by globally enlarging all labels. A clear state model often improves usability more than a decorative redesign.

Pass when the complete task and its interruption cases have predictable focus and exit behavior. Fail when back closes the wrong layer, when a hidden control remains active, or when switching devices strands the player. Record the tested devices and routes. A desktop mockup is useful layout evidence but cannot establish physical controller or touch usability.

**Prompt:** Map modal ownership, back behavior, and focus restoration for the full task. Include an underlying-list change and a gameplay interruption. Preserve approved UI and distinguish layout inspection from actual input testing. Fix state ambiguity before visual polish.

Related:
- [[28 Reduced-motion presentation equivalents]]
- [[36 Content acceptance by evidence type]]
- [[32 Recruitment blind spots in player research]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
