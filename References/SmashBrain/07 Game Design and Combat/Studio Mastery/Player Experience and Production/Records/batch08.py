from author import add

add(27,'Review input burden across a complete play sequence',['S27'],r'''
## Primary anchor

Microsoft's XAG 107 distinguishes input speed, complexity and duration from button remapping alone. Its guidance includes alternatives for sustained, repeated and simultaneous inputs, with context-specific exceptions. Relevant overview, foundational and implementation sections were read. This is accessibility guidance, not a claim that any particular Roblox device or alternative has been tested. [Official guidance](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107).

## Original production problem

An action may be individually reachable yet uncomfortable or impractical in sequence. A player might move, steer the camera, hold an action and select a target at the same time. Reviewing each button in isolation misses the combined burden. Start with what the player must accomplish across an ordinary encounter and menu transition, not with a screenshot of the control layout.

Build a sequence map for a hypothetical mobile combat task: approach, adjust view, prepare an action, aim, release, evade and reopen the relevant information. Mark which inputs overlap, which require continuous contact, and which require the player to leave another control. Also mark where fingers obscure important information. Do not infer actual reach or comfort from a desktop-scaled mockup.

Create equivalent maps for the supported controller and keyboard contexts. Equivalent goals do not imply identical physical actions. An interface may preserve the same options while needing a different navigation path. Inspect switching between gameplay and menus, because an otherwise usable control scheme can fail when focus remains on a hidden panel or when a held action survives an interruption.

## A proposed sequence review

Begin with a clear statement of the default contract and the intended alternatives. Ask relevant participants to perform the actual sequence using the delivered configuration and their ordinary setup. Record missed intentions, unwanted activation, repeated correction and requests to pause. These observations describe a tested interaction; they are not medical diagnoses or universal judgments about a device.

Review repetition over a representative session rather than approving one successful attempt. A sustained input that is manageable once may become burdensome when it occurs throughout a match. Conversely, reducing the number of presses may create an unclear persistent state. Test how an alternative starts, ends, interrupts and communicates its current condition.

Include recovery from an accidental activation. The appropriate solution depends on the action. A settings selection may allow cancellation before commitment, while a fast attack may require immediate response. Do not apply a generic release-to-activate rule to every gameplay input without examining the purpose. The important obligation is to identify the consequence and the available recovery.

## Preserve owner rules while identifying gaps

SMASH's current Batman glide remains hold Space, release to end. This study does not authorize silently replacing it with a toggle. If a future access option is proposed, document it as a separately scoped choice, explain how it preserves the default contract and request the relevant implementation decision through the main workflow. The same applies to approved locomotion, attack timings and scoped grab rules.

Theme089 and protected ability-card typography also remain constraints. Touch-target or navigation problems should be recorded concretely instead of used as a pretext for a generic rounded-card redesign. Investigate supported hit areas, placement, focus and labeling in the actual environment. An apparently larger button is not evidence that every supported input path works.

## Failure signatures and acceptance

- **Isolated-button approval:** every control is reachable alone, but required overlap is impractical. Review the full sequence.
- **Remapping is treated as complete access:** speed, duration or complexity remains the barrier. Examine the actual demand.
- **Persistent-state surprise:** an alternative continues after the player thinks it ended. Test state cues and interruption.
- **Desktop mockup certainty:** mobile reach and occlusion are inferred from a resized image. Inspect real device conditions.
- **Accessibility overrides approved behavior silently:** an existing control changes without a scoped decision. Preserve the default and surface the proposal.

Pass a design review when burdens and alternatives are explicitly specified and testable. A release claim needs actual relevant-player and device evidence, with limits stated. No accessibility session or control implementation was performed here.

## Claude prompt

“Map simultaneous, sustained and repeated demands across the complete play sequence. Include camera, targeting, menus, interruption and recovery. Preserve approved defaults; propose alternatives explicitly. Do not claim accessibility from button remapping, a screenshot or one successful attempt.”
''',[9,11,18,21,23,28])

add(28,'Give an external playtest a question and an exit contract',['S28'],r'''
## Primary anchor

Steam Playtest documentation describes a test application separated from the main game, controlled admission and the ability to end or reopen testing. It emphasizes setting expectations when access ends. The relevant setup and access-lifecycle sections were read; no Steam account or test was created. Platform mechanics are cited as a production precedent, not Roblox functionality. [Official documentation](https://partner.steamgames.com/doc/features/playtest).

## Original production problem

“Let people try the game” is too broad to define a useful release decision. A test can investigate onboarding, technical reliability, combat comprehension or repeated-session value, but each needs a different participant context and evidence plan. Start by stating the decision that the test should inform and what the current build is capable of exposing.

For a hypothetical arena update, choose one primary question: can a new player understand the first exchange and recover after losing it? Record the exact build, relevant changes, known limitations and required evidence. Separate that question from whether the update can support a large population or whether every hero is balanced. A small focused test should not inherit claims it cannot support.

Write an admission rationale rather than treating all volunteers as interchangeable. Existing fans may know controls and terminology that newcomers do not. Available devices or regions may also shape the result. Document those limits without pretending a convenience sample represents the whole audience. The purpose is to know what can be learned from the actual group.

## Prepare the candidate and the evidence route

Before opening a test, verify that participants can reach the intended activity, understand any known limitations and report a problem through an approved route. Record the candidate's identity in the report so a later fix can be distinguished from the original build. A broken entry flow can prevent the intended question from being tested at all.

Define what would stop or narrow the test. Examples include an inaccessible core path, a persistent failure that invalidates every attempt, or a mismatch between the advertised test and the delivered activity. These are proposed categories, not claimed incidents. Assign responsibility for interpreting the evidence and for communicating any change; this research does not send messages or publish a build.

Use a small triage form: observed behavior, expected behavior, context, reproducibility and consequence. Keep player interpretation distinct from confirmed implementation cause. “The move ignored me” is valuable symptom evidence, but an input trace, state record or observed reproduction is needed to determine whether the cause is rejection, lockout, targeting or presentation.

## Plan the end before the beginning

The exit contract should explain when the test ends, what happens to test progress and how participants will know whether another session is available. Do not imply that test unlocks or temporary content persist unless the project has actually committed to that behavior. An abrupt unexplained removal can damage trust even if it is technically convenient.

Summarize the result around the original question. Include what changed, what remained uncertain and which reports could not be reproduced. A useful test can reveal that the question was poorly framed or that a blocking defect prevented evaluation. Do not convert participation counts or positive comments into a blanket release approval.

For SMASH, this plan remains a proposal. The current live game, roster, movement, Theme089 UI and scoped combat rules are not changed. A future test environment and any external communication require the appropriate task scope and actual tooling verification.

## Failure signatures and acceptance

- **Question drift:** a teaching test is presented as proof of server scale or global balance. Restrict the conclusion.
- **Build ambiguity:** reports cannot be tied to the tested revision. Fix the receipt before interpreting trends.
- **Volunteer certainty:** enthusiastic existing players are treated as representative novices. Record recruitment limits.
- **No ending plan:** access disappears without a clear expectation. Design the exit contract.
- **Feedback volume equals readiness:** many reports or compliments substitute for resolved release gates. Return to evidence.

Accept the test plan when its question, build, admission rationale, stop conditions and ending are coherent. Accept a release only after the relevant actual evidence supports it. No external playtest occurred in this session.

## Claude prompt

“Define the release decision this playtest can inform, its exact candidate and participant limits. Prepare entry, reporting, stop and exit contracts. Distinguish symptoms from causes and participation from readiness. Do not create accounts, publish builds or send invitations as part of writing the plan.”
''',[7,12,20,24,26,27,29])

add(29,'Route Claude by the missing evidence rather than by a grand role title',['S29'],r'''
## Primary anchor

Anthropic's context-engineering article emphasizes relevant context, incremental retrieval, persistent notes and clear tool boundaries. It also discusses the costs and tradeoffs of these approaches. The main article was read; no efficiency benchmark or model configuration was tested. The routing method below is an original adaptation for this vault and does not guarantee lower usage or better output. [Primary engineering account](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents).

## Original production problem

Calling an assistant a studio director does not tell it which evidence is missing. A complaint about animation might require source playback, rig inspection, trajectory comparison or runtime state review. The efficient next step depends on the unresolved question. Route the task by that question before loading a large collection of loosely related notes.

Begin with a compact task receipt: requested outcome, current artifact, current owner constraints, accepted features, observed defect and available evidence. Mark observations separately from reports. “The owner reports twitching” is not the same as “the reviewer saw a discontinuity at this transition.” Both can guide work, but they justify different confidence.

Select the smallest relevant knowledge route. A wrong jump structure needs the current character brief and comparable motion evidence. A sound-family cancellation defect needs event ownership and endpoint behavior. A localization overflow needs the actual string, layout state and protected typography. Loading every character and every tool manual would not resolve these questions by itself.

| Unresolved question | First useful evidence | Avoid substituting |
|---|---|---|
| Wrong model silhouette | Comparable reference/candidate views and dimensions | A flattering render from a different angle |
| Twitch during an action transition | Relevant playback plus ownership and entry/exit context | More texture or particles |
| Weak spatial VFX depth | Several viewpoints and actual attachment relationships | One bright frontal still |
| Misleading readiness | State boundaries aligned with presentation | A faster clip without behavior evidence |
| Mobile learning barrier | Relevant device observation and attribution context | Desktop expert success |

## A decision packet for one revision

For a hypothetical Spider-Man review, preserve the approved high jump and spin structure, current combat timing and air/dust direction. Request the candidate and reference in comparable views. If only a still is available, inspect pose or silhouette and leave continuity untested. If a runtime recording exists, record exactly which interval was reviewed. Do not upgrade evidence status simply because the reference has a large file size.

Write competing diagnoses before making broad changes. The apparent twitch might come from conflicting ownership, an entry-pose discontinuity or a misleading camera cut. Ask which observation distinguishes them. Route only that investigation to the relevant technical or animation workflow. If another helper is authorized and useful, give it a disjoint artifact and a precise question; otherwise keep the work in one coherent task.

Require a compact return receipt: evidence inspected, finding, proposed change, preserved constraints, unresolved limits and next check. References should point to the exact files or sections needed to reproduce the reasoning. A large pasted transcript is usually less useful than a traceable finding, but an overcompressed summary that drops an exception can be dangerous to quality.

## Evaluate efficiency honestly

Compare workflows on the same bounded task and artifact revision when measuring them. Track actual usage where the environment exposes it, elapsed active work, unnecessary rereads, rework and acceptance outcome. A shorter response can hide a missed requirement; a longer investigation can avoid repeated failed revisions. Cost and quality need separate observations.

A valid improvement might be fewer irrelevant reads while preserving the same demonstrated acceptance gates. It is not a universal percentage reduction inferred from this article. If usage data is unavailable, report a qualitative process change and the evidence limit. Do not claim that the vault permanently trained model weights or made Claude infallible.

Keep durable notes decision-focused. Preserve the current rule, artifact identity, accepted result, rejected alternative and remaining gap. Retire stale summaries when a newer owner decision supersedes them. The current scoped combat exceptions must survive retrieval; an old blanket rule must not override the latest preferences because its wording is easier to remember.

The earlier [handoff study](../../Professional%20Knowledge%20Library%202026-10-24/Studio%20Practice%20and%20Community%20Evidence/31%20Diagnostic%20records%20that%20survive%20handoff.md) supplies the continuation-record method. This study adds the prior routing decision and the requirement to compare efficiency against equivalent acceptance obligations.

## Failure signatures and acceptance

- **Role inflation:** more impressive role names replace missing evidence. Ask what must be inspected next.
- **Context flooding:** unrelated notes consume attention without changing the decision. Narrow the route.
- **Compression erases constraints:** a short handoff loses timing or approved styling. Preserve decision-critical exceptions.
- **Token-only victory:** usage falls because review was skipped. Compare acceptance and rework too.
- **Assumed learning:** reading notes is described as permanent model training. State the actual retrieval workflow.

Accept a routing proposal when it explains why each resource is needed and what evidence will end the investigation. Demonstrated quality and usage remain measured outcomes, not promises in a prompt.

## Claude prompt

“State the unresolved production question, current artifact and binding owner constraints. Retrieve only the notes and evidence that can change the next decision. Return an inspection receipt and bounded revision, preserving uncertainty and exceptions. Measure usage and acceptance separately; do not claim expertise from a role title.”
''',[12,16,20,21,22,26,28])

add(30,'Make a setback preserve a useful next decision',['S30'],r'''
## Primary anchor

Supergiant's Hades FAQ describes repeated runs that carry knowledge forward, persistent progression, characters between combat and adjustable challenge. It also describes development around community feedback. The FAQ body was read; no run, dialogue sequence or difficulty mode was played. The recovery framework below is original and does not transfer a single-player progression system directly into SMASH. [Primary studio account](https://www.supergiantgames.com/blog/hades-faq/).

## Original production problem

A defeat can create an interesting next attempt, or it can leave the player unsure what mattered. Review the transition after the loss: what is removed, retained, learned and offered next. These categories should be visible in the design rather than buried in a reward screen. A generous reward does not compensate for an unexplained defeat or a long route back to meaningful play.

Create a continuity ledger for a hypothetical challenge. List temporary resources, persistent choices, discovered information, social context and the next available action. For each, state whether a setback changes it and how the player learns that change. Avoid combining loss of progress, unfamiliar menus and mandatory exposition at the same moment unless the intended experience supports that burden.

Consider three different failures: the player understood the threat and mistimed a response; the player never saw the threat; a technical failure interrupted a valid attempt. These should not automatically receive the same diagnosis or remedy. A timing practice option may help the first case, clearer presentation may help the second, and a technical correction is required for the third.

## A recovery-loop experiment

Review the sequence from the final meaningful decision before defeat through the first meaningful decision of the next attempt. Record where the player regains control, which information explains the outcome and what choices are available. Do not measure recovery only by the duration of a loading screen. A fast respawn can still feel inert if the player must repeat irrelevant steps.

Offer a small set of purposeful next actions where the genre permits: retry, practice the misunderstood component, change a relevant choice or leave safely. Explain what each does. A menu with many options is not automatically empowering; it can turn a setback into another comprehension test. Preserve a clear route for a player who simply wants another attempt.

Test whether outcome information helps the next decision without overwhelming the moment. A concise account of the relevant event can be useful; a long list of every statistic may obscure it. Do not invent precise causes such as “you lost because of spacing” without evidence. Where the system knows only the final event, avoid presenting a broader tactical judgment as fact.

## Character and genre adaptation

SMASH can use this lens for defeat, respawn or training review while preserving competitive rules. It does not authorize extra power for losing, changes to recovery timing, new invulnerability or a new progression system. Character presentation should fit the moment without blocking essential control or information. Voice lines and plain-white subtitles remain subject to the current owner's requirements.

A roguelike may deliberately reset temporary choices while retaining knowledge. A survival game may make recovery of lost items a new objective. A puzzle game may reset the arrangement while preserving discovered rules. The continuity ledger helps explain the difference; it does not imply that one loss model is correct for every genre.

Review repeated failure as well as the first defeat. A dramatic sequence that is effective once may become an obstacle on the fifth attempt. Consider whether repeated exposition, unskippable animation or an irrelevant travel segment still serves a purpose. Any skip or acceleration must preserve necessary state and intended player control, and requires actual implementation review.

## Failure signatures and acceptance

- **Unexplained loss:** the result supplies no reliable information for another attempt. Review outcome communication.
- **Reward as distraction:** new currency is added while the underlying failure remains confusing. Diagnose first.
- **Fast respawn, slow return:** control returns quickly but meaningful play is delayed by irrelevant steps. Review the whole loop.
- **Technical failure moralized:** an interruption is framed as poor skill. Separate system faults from player decisions.
- **First-time drama repeats forever:** repeated presentation obstructs learning. Review later attempts explicitly.

Accept a recovery design when losses and retained value are understandable and the next choice serves the intended genre. Whether players feel motivated or respected requires actual observation; no such finding is claimed here.

## Claude prompt

“Map what this setback removes, retains, teaches and offers next. Review from the last pre-defeat decision to the next meaningful action. Separate execution, comprehension and technical failures, and test repeated attempts. Preserve approved rules; do not hide confusion under rewards or invent tactical diagnoses.”
''',[2,7,8,14,23,24,25,28])
