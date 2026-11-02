---
title: "Player choice and avoidable friction"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Player choice and avoidable friction

Friction is useful only when it supports a meaningful decision. Confirming a consequential purchase protects intent; repeatedly confirming a reversible hero preview wastes attention. Audit SMASH flows by asking what uncertainty each step resolves. Keep restrictions that express the game’s rules, such as the match-time M-menu prohibition, distinct from accidental navigation obstacles.

For a proposed flow review, write the player's intention in ordinary language: choose a hero, ready for the next round, inspect a reward, or adjust a setting. Count the points where the interface asks them to make a new decision. A repeated click with no new information is a candidate for simplification, not a reason to redesign approved chrome.

Failure occurs when convenience removes clarity. Automatically equipping a newly acquired hero may surprise someone who only wanted to inspect it. Automatically readying a player after a reward reveal may enter them into a match they did not intend to join.

Validate using reversible paper screens or a future Figma prototype. Give participants an intention without naming the buttons. Observe hesitation, backtracking and mistaken commitments. Test cancel as carefully as confirm. A successful proposal preserves the player's chosen state across interruptions and makes the next consequence predictable, while leaving the existing visual style and combat rules intact.

Research basis: [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) — information hierarchy should support the current player decision. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Game design index](INDEX.md), [Round phases as player promises](Round%20phases%20as%20player%20promises.md), [Ending a session without punishment](Ending%20a%20session%20without%20punishment.md), [Prototype questions before feature scope](Prototype%20questions%20before%20feature%20scope.md)
