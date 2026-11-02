---
title: "First playable readiness beyond preload completion"
date: 2026-10-25
tags: [smashbrain, research, engineering, loading, readiness]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# First playable readiness beyond preload completion

## Production question and evidence

A loading function returns, yet the player enters a grey lobby or uses an invisible attack. Roblox documents that `PreloadAsync` reports final per-asset statuses through its callback; individual failures do not make the method itself fail. It also documents unsupported SurfaceAppearance/MaterialVariant texture-pack preloading and a dynamic `RequestQueueSize`. Source: [ContentProvider](https://create.roblox.com/docs/reference/engine/classes/ContentProvider), official YAML descriptions for PreloadAsync and RequestQueueSize reviewed 2026-10-25. Therefore method completion alone is not evidence that a playable presentation exists.

## Original SMASH adaptation

Define first playable as a set of observable conditions, not a single percentage. The user currently requires a complete first playable lobby and current hero; Skip must not expose missing or grey content. That does not mean every hero, distant map region and optional cosmetic must be loaded before interaction. It means the necessary first experience has a concrete boundary and an honest failure policy.

Separate at least four readiness dimensions: logical state received, required world representation available, required asset outcomes known, and hero/control presentation prepared. A progress display can aggregate tasks for communication, but it must not erase failed required assets by counting them as completed. “Finished attempting” and “ready to show” are different states.

Keep the required set versioned and reviewable. An animation asset added to the current hero's first usable move must enter the relevant readiness contract or have an intentional late-readiness fallback. Conversely, bulk preloading unrelated hero libraries can slow entry and inflate memory. The set should follow the actual opening interaction and current selection, not every descendant in the game.

## Concrete readiness table

For each required item, record its role, identifier, dependency, attempt state, final result and presentation check. A required lobby material, hero rig representation and first attack animation are not interchangeable rows. Some readiness can be observed through asset status; some requires current-world availability or a controlled visual inspection. Do not pretend an unsupported preloading API validates a material pipeline that it does not cover.

Test the decision table with a successful required set, one required failure, delayed world availability, a hero change during loading, and Skip pressed while a required item remains unresolved. Expected behavior should be written before implementation. Skip may bypass optional waiting or decorative sequence according to the product design, but must not assert that failed required content is ready. If a new hero selection supersedes the old loading operation, late completions must not release the new gate accidentally.

A fallback needs a named quality level and a clear owner decision. Replacing a missing attack with an unrelated animation may violate character identity even though it avoids an error. For required content with no acceptable fallback, retain a clear recovery state and retry path rather than silently entering broken gameplay. This study does not prescribe new UI styling; Theme089/Inked Steel remains approved.

## Failure signatures and acceptance

Look for percentages moving backward because a dynamic queue is used as the denominator, a gate releasing after all attempts despite failures, stale hero requests completing a newer selection, and textures that appear only after the first camera reveal. Also distinguish cold-cache, warm-cache and streamed-return scenarios. A successful repeat on the developer's machine does not establish a cold-start experience.

Acceptance requires that every required condition has evidence, unresolved or failed conditions remain visible to the gate, and optional work cannot indefinitely block the first playable state. Capture the initial reveal and first ordinary interaction, not only the loading screen. Performance acceptance includes join latency and memory on a real target device; loading more content is not automatically a quality improvement.

This note deliberately does not change the concurrent loading implementation. It provides a review model for the authorized live task to compare against current scripts. No new asset download, playback capture or live loading test occurred here.

## Claude task prompt

“Build a versioned first-playable contract for the current lobby and selected hero. Separate attempted, succeeded, failed, world-present and presentation-ready states. Evaluate Skip and hero-change races against that contract. Use real per-item outcomes rather than RequestQueueSize as proof, preserve the approved UI, and report exactly which cold-start evidence is still missing.”

Related: [EP09 Streaming return without duplicate subscriptions](EP09%20Streaming%20return%20without%20duplicate%20subscriptions.md), [EP04 Replicated animation and local pose correction](EP04%20Replicated%20animation%20and%20local%20pose%20correction.md), [EP07 Nonmesh effects and screen coverage budgets](EP07%20Nonmesh%20effects%20and%20screen%20coverage%20budgets.md), [Batch index](INDEX.md)
