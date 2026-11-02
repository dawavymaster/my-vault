---
title: Accessibility without changing competitive promises
date: 2026-10-24
tags: [studio-practice, accessibility, ui, player-experience]
status: researched-proposed-method
implementation: false
---

# Accessibility without changing competitive promises

Related: [Study index](INDEX.md) · [Attention hierarchy](07%20Combat%20attention%20and%20UI%20hierarchy.md) · [Learning transfer](06%20Learning%20transfer%20and%20unbiased%20playtests.md)

## Primary evidence and its limits

Santa Monica's lead UX designer Mila Pavlin described scalable text and icons, controller remapping, configurable captions, contrast options and additional audio cues for God of War Ragnarök. Some options affect traversal or combat assistance in that single-player game. They demonstrate a broad access surface, not a direct competitive rule set for SMASH. [Accessibility features revealed, 2022-05-19](https://blog.playstation.com/?p=364812). The article was read; its embedded demonstrations were not played.

## Original invariant-based method

Begin with the information or input barrier, not a checklist of borrowed features. A player may be unable to distinguish a threat's color, maintain a long hold, read small text, tolerate abrupt camera motion or hear a warning. Each barrier has different possible solutions and different competitive implications. Ask what essential message or action must remain accessible.

For each proposed option, write two invariants. The information invariant states what the player is allowed to know. The gameplay invariant states which authoritative rules remain the same. For example, an alternative cue may communicate a visible attack warning without revealing an unseen opponent through a wall. A remapping feature should preserve the permitted action, cooldown and server validation.

Do not treat accessibility as permission to weaken the approved visual identity. A compatible adjustment may retain Theme089/Inked Steel while changing text scale, contrast or motion intensity. Conversely, preserving a theme is not a reason to ignore a demonstrated reading barrier. Record the precise requirement and proposed smallest change for later review.

## Worked example: reduced camera motion

Suppose a cinematic impact uses camera shake while the attacker and target remain in a shared battle. The access question is whether reduced shake still conveys the same accepted result and the next actionable moment. Keep required warning, contact confirmation and recovery information visible. A steadier camera should not silently remove critical timing, nor should the default camera hide threats so badly that the option becomes a practical requirement.

Test default, reduced and disabled shake using the same event sequence. Review full-speed playback for discomfort-related motion patterns, while recognizing that developer observation cannot certify comfort for every player. Ask affected participants for their experience if research is conducted. Do not infer a person's diagnosis or sensitivity from behavior alone.

If a cutscene temporarily takes control of the camera, define a safe return: orientation, target context, input state and any ongoing hazard. The access option must not leave the character facing an unrelated direction or restore controls before the visible state indicates readiness. This is an acceptance requirement for future implementation, not evidence that a current cutscene fails.

## Worked example: redundant threat cues

Suppose two abilities differ only by red and green glow. Add a distinct silhouette or motion pattern appropriate to each approved attack rather than relying on a color replacement alone. Preserve the cue's spatial relationship to the attacker and its timing. An optional audio cue can supplement that information, but it should not expose an event otherwise hidden from the player.

Review muted play, grayscale inspection, small display size and different backgrounds as diagnostic conditions. These do not simulate every disability and should never be reported as a complete accessibility certification. They can expose avoidable dependence on one channel before specialist or user testing.

## Failure signatures and review gate

Fail when a setting label does not explain its effect, when text scaling clips essential controls, or when remapped prompts still display the original binding. Fail when a contrast mode supplies privileged information, when an alternative cue changes warning timing, or when reducing effects removes the only indication of accepted damage.

A pass requires the specific barrier to be addressed in the tested scenario, preserved gameplay invariants and reversible settings with understandable defaults. Include first launch, settings reset, device change and reconnect in future implementation checks. State which participants, devices and settings were tested. This research contains no user study or claim of complete accessibility coverage.

## Useful connections

- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
- [Counterplay information](02%20Counterplay%20as%20a%20defender%20contract.md)
- [Existing first-session guide](../../../07%20Game%20Design%20and%20Combat/Studio%20Playbook/Player%20Experience/03%20Make%20the%20first%20session%20understandable%20on%20every%20input.md)
- [Production review gates](11%20Reference%20fidelity%20and%20production%20reviews.md)
