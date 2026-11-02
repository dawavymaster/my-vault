---
title: "First divergence and causal journals"
tags: [studio-practice, engineering, reliability, original-synthesis]
date: 2026-10-24
status: researched-production-guidance
implementation: false
---

# First divergence and causal journals

## Evidence and scope

Riot Games' **Determinism in League of Legends: Implementation** (2017-06-20) distinguishes useful gameplay determinism from reproducing every implementation detail. It describes recording external influences and warns that a random seed alone cannot repair differences in random-call ordering. [Primary article](https://www.riotgames.com/en/news/determinism-league-legends-implementation).

Review mode: relevant implementation sections and conclusion read; code examples inspected as text; no replay system implemented. This note proposes a smaller diagnostic method for SMASH, not a claim that Roblox physics can be reproduced bit-for-bit.

## Original SMASH adaptation: replay decisions before replaying worlds

Begin with a causal journal for one action. Capture a compact initial state, ordered admitted commands, externally supplied outcomes, definition version, actor generation, and the reasons for decisions. A useful first target is “why was this ability rejected?” rather than “reconstruct every collision in the match.” The former can often be replayed through a pure decision function; the latter depends on engine state that the project may neither capture nor control.

Separate four evidence levels: recorded observation, deterministic decision replay, approximate scene reconstruction, and visual reenactment. A video demonstrates what an observer saw. It does not prove what the server evaluated. A reenactment in Blender is an artistic reconstruction unless its inputs and transformations are traceable. Label these levels in both filenames and review reports so a convincing render does not become accidental evidence of correct gameplay.

The journal should include immutable move-definition identity, input sequence, authoritative action identity, current actor generation, evaluated phase, candidate target identity, policy version, admission result, and commitment result. Record bounded summaries of validation failures rather than entire untrusted payloads. Avoid collecting chat, unrelated player data, or persistent identifiers where an ephemeral diagnostic identity is sufficient.

## Concrete example: hit accepted in one run and rejected in another

Compare both runs at the earliest point where their normalized state differs. Perhaps both begin with equal distance and health, but one evaluates the contact window before a cancellation event while the other evaluates it afterward. The relevant difference is event ordering. A final health mismatch occurs later and is less useful for locating the cause.

Make ordering explicit with a monotonic journal sequence assigned by the recorder, alongside the original timestamps. When simultaneous inputs need a tie policy, record that policy rather than relying on table iteration order. Keep visual randomness in a separate stream from gameplay decisions; adding three decorative sparks should not change a later gameplay lottery. This is a design proposal requiring comparison with the actual implementation before use.

For Blender work, the analogous journal is an export receipt. Record source `.blend` identity, scene, action, frame range, rig identity, export settings, applied transforms, and the produced file hash. If two imports differ, compare the first differing stage: authored pose, evaluated pose, exported transform, imported transform, or runtime playback. Re-exporting repeatedly without those identities destroys the opportunity to isolate the first disagreement.

## Failure signatures and acceptance checks

A replay that fails only after a random branch suggests different draw order or an unrecorded outcome. A replay that fails immediately suggests incompatible definitions or initial state. A playback that agrees until respawn suggests actor identity reuse. A Blender export that changes after an unrelated edit suggests hidden scene dependencies, selection-dependent export, or an unrecorded modifier state.

Acceptance requires that the decision harness reproduces the intended subset on the recorded fixtures and clearly rejects incompatible versions. Alter one recorded input deliberately and confirm that the report points to the first affected decision. Verify that two actor generations sharing a player identity remain distinct. Record unsupported fields as gaps rather than silently replacing them with defaults. Hash matches identify bytes; they do not prove artistic quality, legitimacy, or semantic correctness.

## Claude handoff

Ask for a short causal argument: “Show the earliest divergence, the preceding common state, and the smallest input or ordering difference that explains it. State what was recorded versus reconstructed. Propose one fix and one counterexample that could disprove the fix.” This avoids spending context on hundreds of downstream symptoms. Keep the diagnostic adapter narrow and removable; it should not become a parallel gameplay engine whose behavior slowly diverges from the real one.

Related: [Clock domains](01%20Clock%20domains%20and%20contact%20evidence.md) · [Security evidence](07%20Remote%20validation%20and%20bounded%20evidence.md) · [Build identity](10%20Blender%20artifact%20identity%20and%20review%20gates.md) · [Index](INDEX.md).
