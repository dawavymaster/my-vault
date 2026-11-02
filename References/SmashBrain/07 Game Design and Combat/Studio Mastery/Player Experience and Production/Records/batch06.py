from author import add

add(19,'Build rhythm action around an explicit timing contract',['S17'],r'''
## Primary anchor

Tango's Hi-Fi Rush oral history describes early prototypes, shared musical terminology and extensive coordination between music, action and animation. The developers emphasize preserving responsiveness while rewarding rhythm. Relevant prototype, score and gameplay sections were read; no soundtrack or gameplay was reviewed. The timing experiment below is original and does not claim to reproduce Tango's implementation. [Primary developer interview](https://news.xbox.com/en-us/2023/10/04/hi-fi-rush-exclusive-oral-history/).

## Original production problem

“Make everything happen on the beat” hides several decisions. The input can be accepted immediately, judged relative to a beat, presented through a motion that reaches contact later, and followed by an audible confirmation. Those events need an explicit relationship. Otherwise an assistant may delay the whole action to reach a musical boundary and accidentally create an unresponsive game.

Write a timing contract for one hypothetical attack. State what happens on input, which moment is judged, when the visual impact occurs, and when the player can choose the next action. Distinguish the clock used for musical position from a rendered frame count. Ask engineering to verify actual timing support and synchronization behavior rather than inventing an engine guarantee from this design note.

Begin with a simple click track and a deliberately small move set. At a hypothetical 120 beats per minute, a beat lasts 0.5 seconds; that arithmetic is a useful shared reference, not a proposed SMASH balance value. Mark the intended impact and recovery positions relative to that reference. The purpose is to make disagreements visible before a complex soundtrack, camera edit or effect cloud conceals them.

## Test a timing matrix

Review inputs before, near and after the intended beat. For each, record acceptance, judgment, motion start, contact and confirmation. Include an interrupted action and a missed target. A rhythmic success cue should not falsely imply a gameplay hit, and a valid gameplay hit should not be confused with a high-quality timing judgment. These are separate meanings that may need separate presentation.

Then compare a slower and faster authored tempo while preserving the intended action structure. Inspect whether anticipation remains legible, contact remains convincing and the recovery still communicates control. Uniformly speeding a clip may compress the very part that teaches the player what is happening. An adaptation should specify which portions can vary and which contact relationships must remain stable.

Include the actual output conditions in eventual testing. Audio and display paths can contribute to perceived offset, while a recording may introduce its own alignment uncertainty. Do not diagnose a player's timing from a video without understanding the capture. A calibration flow should be evaluated for whether it helps the player, not merely whether it produces a number. No device latency was measured here.

## Preserve freedom and explain failure

Decide what an off-beat input means in this particular game. It could produce a valid lower-ranked action, a changed follow-up or a failed action, but that is a genre and difficulty decision. Do not assume the strictest interpretation is the most professional. Test whether the player can explain the result and still experiment without repeatedly feeling ignored.

For SMASH, this method can inform a choreographed trailer or musical cinematic without converting live combat into a rhythm game. Existing movement and combat timings remain approved constraints. If a cinematic needs an adjusted beat, revise the cinematic plan or seek an explicit gameplay change; do not silently move a hit event to satisfy an edit.

## Failure signatures and acceptance

- **Quantized unresponsiveness:** a press appears ignored until the next beat. Inspect the input-to-presentation contract.
- **One score for two meanings:** a timing reward looks identical to hit confirmation. Separate rhythm quality from contact outcome.
- **Tempo destroys mechanics:** an accelerated take loses anticipation or contact clarity. Review phase-specific adaptation.
- **Capture certainty:** a compressed recording is treated as precise latency evidence. State the measurement limits.
- **Music-led rule drift:** live recovery changes to fit a song without approval. Restore the gameplay contract.

Accept a prototype when its timing meanings are explicit and players can interpret tested outcomes. Smoothness, musical quality and device robustness require actual playback and interaction evidence. None is claimed here.

## Claude prompt

“Define input acceptance, beat judgment, impact and recovery separately. Build a click-track matrix for early, near and late inputs, including interruption and misses. Preserve game rules, explain clock and capture uncertainty, and identify which animation phases can adapt to tempo. Do not claim musical feel or latency from an article or a still.”
''',[1,10,12,14,16,18,22])

add(20,'Plan a social games growth without spending its reliability',['S18'],r'''
## Primary anchor

Innersloth's developer post explains choosing to improve the original Among Us instead of proceeding with a sequel, while server work, core-code changes, accessibility and account features competed with new content. This is a historical account of production pressure, not a current service-status report. The developer body was read; comments were not used as prevalence evidence. [Primary devlog](https://innersloth.itch.io/among-us/devlog/181107/the-future-of-among-us).

## Original production problem

A trend-driven game can gain attention faster than its production process can respond. More content is not the only obligation created by growth. Joining friends, understanding rules, recovering from disconnects and receiving clear updates may become more important as the audience expands beyond the original group. A successful preview cannot establish that these ordinary paths work.

Build a capacity ledger with four kinds of work: maintaining the current experience, addressing observed player barriers, creating new value and learning about uncertain ideas. These categories should have concrete tasks and owners rather than arbitrary percentages presented as universal practice. For a solo AI-assisted workflow, the “owner” is still accountable for evidence, review and delivery; parallel drafts do not remove integration work.

Use a hypothetical social round game with one new theme, one new rule and one unresolved join failure. Compare the obligations behind each. The theme may require art, audio, localization and visual review. The rule needs comprehension, fairness and repeated-round tests. The join failure affects whether friends can play at all. Do not decide solely by which task produces the most attractive screenshot.

## A release-capacity exercise

Write a small release candidate that has a named player benefit and a bounded list of changes. For every change, include its verification cost, rollback or recovery path where applicable, and support questions it may create. Then ask what happens if the release must be delayed or partially removed. A feature that cannot be explained or isolated is a larger production commitment than its first implementation suggests.

Keep a separate hypothesis queue for promising trend ideas. A viral reference can justify an experiment, not an automatic release commitment. Test whether the underlying activity remains understandable when the audience does not know the meme. This extends the earlier loop study by asking whether the team can sustain and explain the result, rather than whether the joke is initially appealing.

Treat maintenance as visible player value. A concise report can say what became more reliable and how it was checked. Do not invent success metrics or promise a cadence that the available review capacity cannot support. If a backlog repeatedly grows despite rapid generation, inspect integration, testing and decision bottlenecks before generating more assets.

## Community evidence and communication

Separate a concrete reproducible report from a general request for more content. Both may matter, but they answer different questions. Record the affected flow, environment, expected result and evidence for a failure. Record the desired experience and uncertainty for a suggestion. Avoid treating the loudest comment as a representative sample or dismissing repeated reports because they are not phrased politely.

No messages are sent by this workflow. Drafting a clear update is different from publishing it. For SMASH, new character research does not automatically authorize adding a roster entry, and a new cinematic concept does not justify changing approved movement or UI. Growth planning must preserve those approval boundaries.

## Failure signatures and acceptance

- **Content masks reliability:** frequent themes ship while common entry paths remain broken. Review ordinary player journeys.
- **Invisible integration cost:** multiple drafts are counted as completed features before they work together. Track delivered evidence.
- **Unfunded cadence:** promises assume every week is available for new content. Include maintenance and verification work.
- **Audience mismatch:** a round only makes sense to players who already know the trend. Test the premise explanation.
- **Anecdote inflation:** one community post becomes a claim about all players. Preserve the evidence level.

Accept a release plan when its benefit, obligations and verification path fit the actual capacity. This note does not establish a successful live operation or predict commercial success. It supplies a way to make those production decisions more explicit.

## Claude prompt

“Compare maintenance, observed barriers, new content and uncertain experiments in a capacity ledger. For this proposed update, identify the player benefit, integration and verification work, ordinary journey risks and communication needs. Keep trends as hypotheses until tested. Do not claim release readiness from generated assets or publish messages without authorization.”
''',[6,8,14,17,21,22])

add(21,'Test localized interfaces as behavior as well as text',['S19','S20','S21'],r'''
## Primary anchor

Microsoft's globalization guidance discusses variable text length, reading direction and separating localizable resources from code. Bungie's localization issue page records examples involving wrong instructions, missing text or audio and interface loading problems. Both bodies were read. The Bungie list is evidence of reported failure categories, not a claim that each old issue remains reproducible today. [Microsoft guidance](https://learn.microsoft.com/en-us/windows/apps/design/globalizing/globalizing-portal) and [Bungie issue record](https://help.bungie.net/hc/en-us/articles/360048722292-Destiny-2-Known-Localization-Issues).

## One primary UI example actually inspected

David Candland's [2016 Bungie deck](https://media.gdcvault.com/gdc2016/Presentations/Candland_David_Tenacious_Design_and.pdf) discusses localization on PDF pages 41–51. [Rendered page 45](Records/References/Bungie-UI-Localization-45.png) shows three equal-width controls containing different strings; the wide-letter row visibly overflows while narrow letters occupy less space. This supports checking rendered width instead of relying on character count. It does not authorize copying that visual style into Theme089, and no talk or interface was played.

## Original production problem

A translated label can fit perfectly and still tell the player to do the wrong thing. A correct translation can also become unusable if a menu clips it, changes order unexpectedly or loses focus during a language switch. Review semantic correctness, layout and interaction as independent dimensions. A screenshot of English text does not settle any of them for another language.

Create a small string contract for an ability card, an unavailable-action message, a reward description and a settings option. Record the exact meaning, the player decision it supports, variable values and terminology that must remain consistent. Provide context to the reviewer: where the text appears and what happens before and after it. An isolated string such as “charge” may refer to an attack, a resource or a payment; the word alone is insufficient evidence.

Treat AI-generated translation as a draft requiring appropriate language review. Do not label it verified because it is fluent or because a second model agrees. The person or method checking it needs access to the gameplay meaning. For critical instructions, ask the reviewer to explain what action the text asks for and compare that explanation with the actual behavior.

## A layout and state matrix

Test representative short and long strings, supported writing systems, variable values and the current target displays. Include selected, focused, unavailable, loading and error states. A card may look fine until an explanation wraps into the action area. A truncation that hides a decorative title differs from one that hides a restriction; classify the consequence before choosing a remedy.

For SMASH, Theme089/Inked Steel and protected ability-card text sizes remain constraints. Do not solve every overflow by shrinking X/C/V/G/Q labels or replacing the approved design with generic rounded cards. Investigate spacing, grouping, available width or approved wording first. If the constraints genuinely conflict, report the concrete case rather than silently changing the design. Voice-line subtitles remain plain white text without a background.

Review language switching as an interaction, not only a fresh launch. Check whether the selected item, setting values and current task remain understandable. Test fallback behavior when a string or voice asset is unavailable. The fallback should avoid inventing a new gameplay meaning. This note does not prescribe unsupported Roblox APIs; implementation support must be verified separately.

## Cross-channel consistency

Compare the displayed term, spoken term, control hint and relevant tutorial reference. A polished voice line that names an action differently from the menu can create unnecessary learning work. Likewise, a localized numerical description should describe the same current contract as the source language. Keep a revision link between the gameplay change and the affected text so old instructions do not survive unnoticed.

Do not infer a player's language from their region or assume every player uses one language across all communication. The project should define supported choices and test them deliberately. This is an interface design requirement, not a demographic conclusion about the audience.

## Failure signatures and acceptance

- **Fluent but wrong:** natural text describes the wrong action, target or condition. Review meaning with gameplay context.
- **Layout-only approval:** fitting strings are accepted without checking interaction states. Expand the matrix.
- **Switch regression:** changing language loses text, selection or a usable route back. Test the transition.
- **Terminology drift:** UI, audio and tutorials use conflicting names. Maintain a shared semantic contract.
- **Unauthorized shrink:** protected typography changes to conceal overflow. Preserve the owner's constraints and escalate the actual conflict.

Accept a localized flow only for the languages, states and devices actually evaluated. No translation, language review or runtime check occurred here. The result is a production protocol and proposed matrix, not a claim of multilingual readiness.

## Claude prompt

“Create a semantic contract for these strings, with context and stable gameplay terminology. Review meaning, layout and language-switch behavior separately. Preserve Theme089, protected sizes and subtitle styling. Label machine translations as drafts and report evaluated languages and states precisely. Do not infer correctness from fluency or a single screenshot.”
''',[7,9,11,18,20,22])

add(22,'Deliver sound assets with behavioral contracts and reviewable variants',['S13'],r'''
## Primary anchor

SOMA's sound-production account describes dialogue passing through distinct fictional devices and spaces, with substantial work required to make those assets behave consistently in game. The relevant article sections were read, including the audio team's production commentary. No audio examples were heard. This note proposes an original small-team handoff workflow rather than recreating that pipeline. [Primary production account](https://frictionalgames.com/2015-09-soma-behind-the-sound/).

## Original production problem

A folder of good recordings is not an integrated sound system. The next person needs to know what triggers each asset, what it means, which variants belong together, how it ends and what should happen if the action is interrupted. Without that contract, an assistant may choose a pleasing file and attach it to the wrong event, then mistake more variation for polish.

Create a sound family around one hypothetical ability. Separate preparation, committed action, contact, miss, interruption and residual ambience. Not every phase needs a unique asset; the purpose is to make the decisions explicit. Record whether the sound belongs to the actor, the contact location, the listener or the environment. That ownership should be verified in the delivered system rather than assumed from a filename.

For each family, keep a compact manifest: stable identifier, intended event, revision, source provenance, variation group, loop status, intended endpoint and review status. Reference material is not automatically a production asset. A downloaded showcase should remain evidence unless its actual use is authorized and appropriate. This study does not create or license audio files.

## A reviewable handoff

Deliver a small comparison set with a clear question. For example, variant A may emphasize mechanical weight while variant B emphasizes speed. State the intended difference and keep unrelated mix changes fixed. Otherwise a reviewer may choose the louder candidate without realizing that loudness, duration and texture all changed together.

Review the asset in three contexts: isolated recognition, its actual event sequence and the relevant concurrency case. Isolation helps identify the sound's character; sequence checks meaning and interruption; concurrency checks whether it survives the surrounding experience. Passing one context does not substitute for the others. Record the actual playback environment and what was heard.

Add a cancellation checklist to the handoff. What stops when the actor is removed, the ability fails, the target changes or the cinematic is skipped? Which tail may continue, and why? A long residual sound can be intentional, but an orphaned loop is a behavior defect. Distinguish those cases in the specification before a reviewer encounters them.

## Variant quality and content scale

Variation should preserve the family's meaning. If one random variant sounds dramatically stronger, players may infer a different outcome. If repeated variants are nearly identical, a large file count may add storage and review cost without a meaningful perceptual benefit. Design a small comparison that asks whether the variation reduces repetition while retaining recognition. Do not claim that question is answered without listening.

For SMASH, retain the owner's sound objections and approved subtitle presentation. The rejected Battle Beast impact should not reappear through an unreviewed alternate filename. Link the rejection to the sound family and the tested context. If a voice line changes, keep its subtitle and trigger relationship reviewable; a correctly written line can still play at the wrong moment.

The same manifest can help a simulation's machine sounds or a horror game's intercom messages, but the semantic jobs differ. A machine-state cue may need stable diagnostic meaning, while a fictional damaged recording may deliberately reduce intelligibility. That artistic choice still needs to preserve any information essential to the player's task.

## Failure signatures and acceptance

- **Asset-only delivery:** files exist but triggers and endpoints are unspecified. Complete the behavioral contract.
- **Random meaning:** variants imply different strength or outcomes unintentionally. Review the family as a set.
- **Orphaned playback:** removal or cancellation leaves a loop behind. Check lifecycle ownership.
- **Rejected asset returns:** an alternate revision bypasses the known feedback. Preserve family-level review history.
- **Unheard approval:** a waveform or export log is treated as sound-quality evidence. Require actual listening.

Accept a handoff when the assets, behavior and review evidence are traceable. Runtime cleanup and listening quality remain separate release gates. No sound asset was authored, listened to or integrated in this research session.

## Claude prompt

“Define this sound family's events, ownership, variants and endpoints. Produce a small comparison with one controlled question, plus isolated, sequenced and concurrent listening cases. Preserve rejection history and subtitle synchronization. Distinguish reference files, authored assets and delivered behavior; do not claim audio quality from file counts or metadata.”
''',[10,12,15,16,19,20,21])
