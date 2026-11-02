from author import add

add(51,'Expose the mastery loop inside ordinary play',['S53'],r'''
## Primary anchor

Nintendo's Pikmin 4 interview describes separating control barriers from strategic depth, integrating focused challenges into the main journey and supporting short retries. The full Part 2 body was read, including the developers' account of testing and player freedom. Those are their reported decisions, not independently inspected test results. No gameplay or linked demonstration was viewed. [Developer interview](https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-10-pikmin-4-part-2/).

## Original production question

A game can contain a strong mastery activity that most players never find. Hiding it in an optional menu may keep the main flow simple, but it can also separate the fun of improvement from the experience newcomers actually encounter. The task is to expose a small, understandable improvement loop without turning every session into a mandatory lesson.

Describe the loop as attempt, consequence, explanation opportunity, revised plan and another attempt. Identify which step the ordinary game already provides and which one is missing. A player may receive repeated failure without enough information to change a plan. Another may understand the mistake but need to replay too much unrelated content before trying again. These are different production problems.

## Proposed fighter practice route

Imagine a voluntary SMASH practice encounter focused on spacing after a missed attack. The first task is not “win ten matches.” It is to recognize the miss, identify the available recovery state and choose the next legal action. Use actual current timings when implementation is later inspected; this research does not change the approved 1.1-second post-combo recovery or scoped combat rules.

The next attempt should vary one meaningful context, such as relative distance or approach direction, while preserving the underlying rule. A repeated identical script may teach memorization. An entirely different scenario may prevent the player from recognizing what transfers. Ask the participant to state what they will try differently, then observe the next action without coaching.

Expose this activity at a relevant moment through an optional, clear invitation. Do not force someone who wants a normal match into an extended tutorial because they lost. A player may be experimenting, using an unfamiliar device or simply declining practice. The design should preserve the ability to return to ordinary play and avoid treating decline as a defect in motivation.

## Control burden versus strategic burden

If the player knows the intended action but cannot reliably execute the input sequence, repeating strategy explanations is unlikely to help. If the input works but the player does not understand why the choice failed, changing sensitivity may be irrelevant. Record the observed error at the correct layer: perception, planning, input, execution or consequence interpretation.

For a simulation or resource-management genre, use the same separation. A player may enjoy planning an efficient route while struggling with selecting the correct unit. An assistance proposal should target the control obstacle without silently choosing the entire plan. Whether that separation succeeds must be evaluated in the actual game, especially when several actions share a button or focus changes under pressure.

## Production scope and feedback

Build one learning slice before a large academy. The slice needs a coherent entry, a task, a truthful result, a retry and an exit. Its content should use existing approved systems wherever possible, with any missing capability stated openly. Adding new currencies, cinematics and unlock trees before validating the learning loop expands maintenance without resolving the central question.

The review packet should record why the slice belongs in ordinary play rather than a separate mode. It might introduce a recurring decision, clarify a frequently misread state or provide a safe place to try an unfamiliar move. “More content” is not a sufficient placement rationale. No observed retention or learning improvement is claimed here.

## Acceptance and Claude evaluation

Pass the design exercise when it identifies a learnable decision, distinguishes input from planning difficulty, offers a bounded retry and preserves voluntary exit. Fail it if the proposed challenge requires winning to demonstrate learning, introduces unapproved mechanics or assumes every failure needs more explanation. Actual success requires an unassisted transfer check beyond the original practice setup.

Prompt: “Find the missing step in this mastery loop. Propose one optional practice slice using approved mechanics, a context variation and an exit. Explain how you would distinguish control difficulty from planning difficulty. Give the evidence needed to show transfer, and leave unobserved learning outcomes unknown.”
''',[7,18,27,50])

add(52,'Converge a release around completion obligations',['S54'],r'''
## Primary anchor

Supergiant's June 2020 Hades roadmap identifies ending content, polishing, platform work and localization as launch obligations. Its adjacent patch records distinguish fixes, tuning and presentation changes. The relevant roadmap and selected patch sections were read through the official archive; embedded media were not viewed. This historical plan does not establish a reusable schedule, staffing ratio or current product state. [Official archive and roadmap](https://www.supergiantgames.com/blog/5/).

## Original production distinction

A backlog is a list of possible work. A completion obligation explains what must be true for a particular release to be coherent. Without that distinction, an AI assistant can keep adding visible features while leaving the same entry, exit, failure or delivery gaps unresolved. The project appears busier without becoming more complete.

Define the release promise in player terms. For a proposed arena update, it might be a playable character with understandable abilities, correct existing rule integration, complete feedback and reliable return to ordinary play. The promise is not a count of meshes, effects or notes. List the evidence needed to support each part and the dependency that can block it.

## A hypothetical character delivery board

Create four columns: required for the promise, required because another obligation depends on it, desirable but deferrable, and unresolved. A hero animation belongs in the first column when it is necessary to understand an ability. A decorative victory flourish may be deferrable. Cleanup after interruption may be required even though it is almost invisible in a showcase.

Then add a dependency map. Animation entry and exit compatibility can depend on current movement and ability state. VFX placement can depend on the approved contact beat. Voice timing can depend on interruption rules. A trailer should depend on representative delivered behavior, not merely the existence of an impressive authoring preview. This map helps Claude sequence work without claiming that all dependencies are known in advance.

Do not cut a feature by deleting only its visible asset. If a proposal is deferred, inspect references, UI promises, progression requirements, tutorial explanations and fallback behavior. A partial removal can leave a dead button or an unreachable objective. The actual implementation remains untouched in this research track; the exercise is a planning method.

## Reopening rules

Convergence does not mean refusing useful feedback. It means making the cost of a new requirement explicit. When a reviewer asks for another effect layer, ask which player-facing failure it addresses and which completed obligations it may invalidate. A change that solves a serious readability defect may deserve priority. A preference for novelty can wait if it expands the regression surface without improving the release promise.

Use a small decision record: request, evidence, affected obligations, chosen action and checks to repeat. Do not assign arbitrary confidence or severity numbers to make the board look scientific. If the impact is unknown, a bounded investigation is the next task. Preserve prior accepted work and identify the earliest gate that now needs reopening.

## Efficient Claude work packets

Give Claude one completion obligation, the relevant source and current artifact, the accepted boundaries and the return format. A broad command to make the entire game AAA makes it difficult to tell whether the next action closes a real gap. A useful packet might ask for an interruption audit of one move and require a report of actual inspected transitions, unresolved branches and the smallest corrective proposal.

Usage efficiency comes from avoiding unrelated retrieval and repeated rework, not skipping review. No token saving or quality equivalence has been measured here. Compare future task runs only when they carry the same acceptance obligations and evidence access. A shorter answer that ignores a required cleanup case is not a successful optimization.

## Failure checks and prompt

Fail a release plan that measures completion by feature count, hides unresolved dependencies, or treats a successful export as a delivered player experience. Pass the planning exercise when each obligation has an owner, evidence requirement, dependency and explicit deferral consequence. Runtime readiness still requires actual implementation checks.

Prompt: “Turn this release promise into completion obligations. Separate required, dependent, deferrable and unknown work. Show what a proposed cut would leave behind, and identify which accepted gates a new request reopens. Return the next bounded task rather than expanding scope automatically.”
''',[12,28,29,54])

add(53,'Re-teach inference when social game rules change',['S55'],r'''
## Primary anchor

Innersloth's November 2021 update introduces configurable roles, including a crewmate who can use vents and an impostor who can change appearance. The same post documents cosmetic progression, account considerations and changed controls. The main post was read; its trailer and interface images were not reviewed. This is historical documentation, not a current-client test or evidence that players understood the update. [Official update](https://www.innersloth.com/new-roles-cosmicubes-out-now-emergency-meeting-33/).

## Original production problem

An update can preserve a familiar action while changing what that action means. In a social deduction game, a previously reliable clue may become ambiguous. In an arena fighter, a new defensive mechanic may change what a familiar pose predicts. Returning players can therefore be confidently wrong even when they already know the controls.

Create an inference migration table. For each changed rule, list the old observation, the old conclusion, the new possible explanations and the information available in the current session. Distinguish a deliberate ambiguity from an accidental missing explanation. The goal is not to eliminate deception in a deduction game; it is to make the boundaries of legitimate inference understandable.

## Hypothetical social-mode exercise

Suppose a fictional party game once treated entering a restricted passage as strong evidence of a hidden role. A new public role may also use that passage. Before shipping the update, test a returning player's interpretation with the new role enabled, disabled and configured at an unfamiliar probability. The exercise should state the actual setting rather than assume all servers share one ruleset.

Ask players what they observed, what they concluded and what would change their mind. Do not coach the correct answer during the first observation. A mistaken conclusion can reveal a stale mental model, an unreadable session setting or an intentional gamble. These should not all be labeled failure to read patch notes.

Use a concise session-level explanation of changed possibilities where appropriate. Avoid burying the only meaningful rule change in a long news feed. Preserve surprise about which player owns a role while making clear which roles can exist. The same distinction applies to a hypothetical SMASH mode with altered objectives: rules should be knowable without exposing hidden tactical information.

## Configuration is part of the product

Configurable games have multiple experiences, not one default experience plus irrelevant options. A host's setting can change the meaning of an action for everyone else. Review the path from configuration to joining, observing, acting and reporting a result. A preset name alone may be insufficient if settings were changed afterward.

Do not solve this by forcing a large modal explanation every round. Investigate the smallest reliable presentation that reaches the affected participant at the needed moment. For SMASH, use the current approved UI language and preserve protected text sizes; this note authorizes no theme redesign. A rule explanation must remain truthful when settings differ from defaults.

## Content and economy boundaries

An update may also introduce cosmetics and progression. Keep its gameplay explanation separate from its purchasing explanation so a player does not mistake a paid appearance for a new mechanical capability. Any proposed economy needs transparent earning and ownership rules, but this note does not recommend copying the historical currencies or account flow from another product.

For trend-driven games, novelty should not erase the shared understanding that makes social play possible. A new joke skin, movement pose or disguise can alter recognition even when it has no programmed power. Review silhouette, voice and visual affordances in context. “Cosmetic only” in code does not automatically prove perceptual equivalence.

## Acceptance and Claude prompt

Fail an update review that checks only new-player instruction, assumes returning players read announcements, or ignores nondefault configurations. Pass the proposed migration plan when it identifies changed inferences, explains session possibilities and tests both returning and unfamiliar participants. No actual comprehension test was conducted in this session.

Prompt: “List the conclusions an experienced player could now draw incorrectly from familiar actions. Separate intentional hidden information from rules the session must communicate. Design a minimal explanation and three configuration cases. Preserve current UI and mechanics, and do not equate a cosmetic label with proven perceptual fairness.”
''',[6,21,24,49])

add(54,'Give players a satisfying stopping point without closing mastery',['S56'],r'''
## Primary anchor

In a 2020 interview, Supergiant's Greg Kasavin describes intended narrative stopping points in Hades and a wish to let players obtain closure without feeling required to continue. The interview body was read, including direct developer testimony about planning and feedback. No retention data, player sessions or gameplay were inspected. This source supports an intentional design precedent, not a causal success formula. [Developer interview](https://www.gamedaily.biz/escaping-the-underworld-supergiants-greg-kasavin-on-the-development-and-success-of-hades/).

## Original production distinction

Designing a reason to return is different from making it hard to leave. A session can end with a meaningful accomplishment and still leave optional goals available. The production question is where the game communicates that the current commitment is complete, what remains unresolved and whether another action is genuinely optional.

Map the session's commitments. A ranked match, a cooperative expedition, a short puzzle and a collection task create different expectations. Identify the point at which the game has delivered the promised result. Then inspect what immediately follows: a result explanation, an automatic queue, a reward claim, a story beat, a new countdown or an unclear save state. The transition can respect closure or obscure it.

## A proposed SMASH session review

Use a hypothetical sequence of match end, results, optional rematch and exit. The player should be able to understand the outcome, see any legitimate earned progress and decline another match without losing what the completed match earned. This is an original design exercise, not a description of the current live implementation.

Review the same sequence after a win, a loss, a disconnect and an interrupted reward display. Distinguish the visible presentation from the persistence contract. A reward animation that never finishes does not tell the reviewer whether progress was saved. A result screen that disappears quickly may obscure a learning opportunity even when persistence works correctly. The implementation would need separate checks.

For a cooperative mode, one player's stopping point may arrive before another's. Make the consequence of leaving explicit and consider whether there is a natural regroup boundary. Do not quietly conscript players into another commitment through a leader's automatic action. Equally, do not promise consequence-free departure from an active shared challenge unless the system actually supports it.

## Optional mastery after closure

After a complete session, offer a meaningful next possibility: practicing one identified skill, trying another character, revisiting a discovered route or choosing a harder optional challenge. Explain what changes. Avoid an endless list of red notification badges that makes every completed activity feel unfinished.

A learning summary should be careful about inference. It may accurately report an observed action count if the telemetry supports it, but it should not invent advice such as “you lost because you were too aggressive” from a crude statistic. Better future feedback connects a concrete replay event to a question the player can investigate. This study does not add telemetry or claim any current analytics capability.

For horror, a stopping point can preserve atmosphere while making saving and continuation clear. For a social trend game, it can allow a group to end a joke or event naturally instead of stretching novelty into obligation. For a simulation, it can acknowledge a completed construction or plan without forcing another timer. These are genre-specific proposals requiring playability review, not claims that one pattern fits every audience.

## Evidence for ethical engagement

Do not judge the design solely by session length. A shorter satisfied visit may fulfill the intended promise; a long visit may reflect confusion, waiting or inability to stop safely. Future research should combine bounded observation with voluntary player explanation and appropriate behavior evidence. Record the difference between wanting another session and feeling compelled to finish an unresolved interface task.

Acceptance is concrete: the proposed end state is understandable, earned outcomes are represented truthfully, the next commitment is optional and departure consequences are clear. Fail if the plan uses loss anxiety, unexplained expiring progress or concealed auto-commitment to extend play. No retention lift or business outcome is asserted.

Claude prompt: “Trace this session from commitment to completion, optional continuation and departure. Identify where closure becomes ambiguous. Propose one improvement that preserves legitimate shared-game consequences and explains persistence. Separate measured behavior from interpretation, and leave future retention effects unclaimed.”
''',[8,25,30,52])
