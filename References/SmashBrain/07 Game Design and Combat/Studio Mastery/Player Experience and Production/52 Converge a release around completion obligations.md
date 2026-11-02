---
title: "Converge a release around completion obligations"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-study-and-original-proposed-experiment
implementation_tested: false
---
# Converge a release around completion obligations

## Primary anchor

Supergiant's June 2020 Hades roadmap identifies ending content, polishing, platform work and localization as launch obligations. Its adjacent patch records distinguish fixes, tuning and presentation changes. The relevant roadmap and selected patch sections were read through the official archive; embedded media were not viewed. This historical plan does not establish a reusable schedule, staffing ratio or current product state. [Official archive and roadmap](https://www.supergiantgames.com/blog/5/).

Adam Robinson-Yu separately describes developing much of A Short Hike himself while choosing a readable visual style and designing for off-path exploration. His full production article was read; its clips and soundtrack were not reviewed. [Creator account](https://blog.playstation.com/2021/08/05/crafting-a-tiny-open-world-a-look-behind-the-scenes-at-the-creation-of-a-short-hike/).

## Original production distinction

A backlog is a list of possible work. A completion obligation explains what must be true for a particular release to be coherent. Without that distinction, an AI assistant can keep adding visible features while leaving the same entry, exit, failure or delivery gaps unresolved. The project appears busier without becoming more complete.

Define the release promise in player terms. For a proposed arena update, it might be a playable character with understandable abilities, correct existing rule integration, complete feedback and reliable return to ordinary play. The promise is not a count of meshes, effects or notes. List the evidence needed to support each part and the dependency that can block it.

## A hypothetical character delivery board

Create four columns: required for the promise, required because another obligation depends on it, desirable but deferrable, and unresolved. A hero animation belongs in the first column when it is necessary to understand an ability. A decorative victory flourish may be deferrable. Cleanup after interruption may be required even though it is almost invisible in a showcase.

Then add a dependency map. Animation entry and exit compatibility can depend on current movement and ability state. VFX placement can depend on the approved contact beat. Voice timing can depend on interruption rules. A trailer should depend on representative delivered behavior, not merely the existence of an impressive authoring preview. This map helps Claude sequence work without claiming that all dependencies are known in advance.

Do not cut a feature by deleting only its visible asset. If a proposal is deferred, inspect references, UI promises, progression requirements, tutorial explanations and fallback behavior. A partial removal can leave a dead button or an unreachable objective. The actual implementation remains untouched in this research track; the exercise is a planning method.

## A worked obligation boundary

Suppose a fictional release candidate promises one usable ability and a short promotional clip. The ability's contact silhouette has been accepted in an authoring preview, while delivered interruption behavior is unknown. The clip currently shows only the accepted preview. The next obligation is to establish delivered behavior, not to infer it from the preview or discard the accepted silhouette.

If a new request adds a dramatic camera orbit, list the consequences: target visibility, camera return, interruption, spectator presentation and trailer honesty may need new review. The request may still be worthwhile, but its cost is broader than adding a camera keyframe. If the orbit is deferred, the release promise should not continue to advertise it. This keeps creative iteration possible while making scope changes concrete and reviewable.

## Reopening rules

Convergence does not mean refusing useful feedback. It means making the cost of a new requirement explicit. When a reviewer asks for another effect layer, ask which player-facing failure it addresses and which completed obligations it may invalidate. A change that solves a serious readability defect may deserve priority. A preference for novelty can wait if it expands the regression surface without improving the release promise.

Use a small decision record: request, evidence, affected obligations, chosen action and checks to repeat. Do not assign arbitrary confidence or severity numbers to make the board look scientific. If the impact is unknown, a bounded investigation is the next task. Preserve prior accepted work and identify the earliest gate that now needs reopening.

## Constraints should shape one coherent experience

For an original small exploration-game exercise, choose a clear promise such as satisfying curiosity in a compact place. Then evaluate every production shortcut against that promise. Reusing a material may be harmless; reusing the same reward behind every path may weaken discovery. A simplified visual style still needs a readable interaction hierarchy and consistent collision expectations.

This is not a prescription to convert SMASH to pixel art or to copy another creator's visual treatment. The transferable question is whether a constraint produces coherent choices across art, content and play. A production plan should preserve the few qualities that carry the experience and defer additions that only increase volume. No development duration or solo-team productivity guarantee is inferred from this precedent.

## Efficient Claude work packets

Give Claude one completion obligation, the relevant source and current artifact, the accepted boundaries and the return format. A broad command to make the entire game AAA makes it difficult to tell whether the next action closes a real gap. A useful packet might ask for an interruption audit of one move and require a report of actual inspected transitions, unresolved branches and the smallest corrective proposal.

Usage efficiency comes from avoiding unrelated retrieval and repeated rework, not skipping review. No token saving or quality equivalence has been measured here. Compare future task runs only when they carry the same acceptance obligations and evidence access. A shorter answer that ignores a required cleanup case is not a successful optimization.

## Failure checks and prompt

Fail a release plan that measures completion by feature count, hides unresolved dependencies, or treats a successful export as a delivered player experience. Pass the planning exercise when each obligation has an owner, evidence requirement, dependency and explicit deferral consequence. Runtime readiness still requires actual implementation checks.

Prompt: “Turn this release promise into completion obligations. Separate required, dependent, deferrable and unknown work. Show what a proposed cut would leave behind, and identify which accepted gates a new request reopens. Return the next bounded task rather than expanding scope automatically.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Accept art and animation through comparable evidence](12%20Accept%20art%20and%20animation%20through%20comparable%20evidence.md), [Give an external playtest a question and an exit contract](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md), [Route Claude by the missing evidence rather than by a grand role title](29%20Route%20Claude%20by%20the%20missing%20evidence%20rather%20than%20by%20a%20grand%20role%20title.md), [Give players a satisfying stopping point without closing mastery](54%20Give%20players%20a%20satisfying%20stopping%20point%20without%20closing%20mastery.md)
