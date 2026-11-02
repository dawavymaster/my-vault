from author import add

add(23,'Separate challenge dimensions before changing the difficulty ramp',['S22'],r'''
## Primary anchor

Nintendo's Wonder developers describe giving players alternative course choices, visible difficulty information and selectable abilities after recognizing that an obstacle considered easy internally could stop another player. This is a historical design account, not a controlled learning result. Part 3's interview body was read; its gameplay examples were not watched. [Primary interview](https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-11-super-mario-bros-wonder-part-3/).

## One selection-screen example inspected

The [official still](Records/References/Nintendo-Wonder-Difficulty-Selection.jpg) places a yellow-and-black course bubble above Mario on a branching world map. A scene preview, reward icons and a labeled difficulty star sit together inside the bubble. This makes the selected destination's information spatially connected to it. The still cannot establish navigation speed, comprehension or actual course difficulty.

## Original production problem

“Stage three is too hard” is not a sufficiently precise revision brief. Difficulty can arise from recognizing the task, selecting a response, executing it, managing several threats, or recovering after failure. Reducing enemy health may help one dimension while leaving the actual barrier untouched. Before changing the ramp, describe what the player must notice and do at each transition.

Create a challenge table for a hypothetical three-encounter training sequence. The first encounter introduces one readable attack. The second changes its position while keeping the response familiar. The third combines the familiar attack with a second decision. For each, record information load, response precision, simultaneity, resource pressure and failure cost. These are review dimensions, not universal numbers to maximize or minimize.

Compare the intended increase with the actual delivered demand. A designer may intend only greater precision, while a darker room also reduces visibility and a new camera angle changes distance judgment. The player experiences all of these changes together. That is why a flat label such as “medium difficulty” cannot explain the transition by itself.

## A controlled ramp experiment

Prepare two bounded variants of the transition under investigation. In the first, keep the new mechanic but restore the prior information conditions. In the second, keep the presentation and simplify the mechanical combination. These variants test competing explanations: poor readability versus excessive simultaneous demand. Do not also change rewards, enemy appearance and the tutorial in the same comparison.

Observe attempts rather than only completion. Record which cue the player noticed, what response they intended and where the attempt broke down. Separate a player who knows the response but struggles to execute it from one who never identifies the objective. A knowledgeable miss can be part of worthwhile challenge; an unexplained failure may teach very little.

Offer a return path to practice the relevant component where appropriate. That path should communicate what it helps with and preserve the player's choice to try the harder task. Optional challenge routes can support different ambitions without pretending every player wants the same pressure. The proposal requires actual player review; a branching diagram alone cannot establish that the choices are understood.

## SMASH application and scope

For a proposed practice sequence, use the current movement and combat contract. Do not weaken a character's competitive move or replace BZ1 locomotion to make a tutorial succeed. Instead, change the practice opponent's authored situation, the explanation or the safe retry context. The latest recovery and scoped exceptions stay intact. A training exercise must teach the real game rather than a contradictory simplified rule.

The same table applies to a platformer, puzzle game or survival encounter, but its dimensions have different weights. A puzzle may demand more inference without faster input. A horror scene may increase uncertainty without making the controls less understandable. Genre adaptation begins with the intended kind of challenge, not by importing an enemy-count curve from another game.

## Failure signatures and acceptance

- **Everything increases at once:** speed, visibility, precision and failure cost rise together. Isolate the intended learning step.
- **Internal expertise defines easy:** experienced developers dismiss repeated novice confusion. Observe the relevant player context.
- **Numerical patch, semantic defect:** health is lowered while the objective remains unclear. Test comprehension separately.
- **Practice teaches a different rule:** assistance changes timing or controls without explaining the difference. Preserve the real contract.
- **Choice without guidance:** several routes exist but their demands cannot be distinguished. Review the decision before the challenge.

Accept a ramp revision when the targeted demand and comparison are explicit and the observed behavior supports the chosen diagnosis. Report tested situations and remaining player differences. No completion rate, learning gain or runtime result is claimed here.

## Claude prompt

“Break this difficulty complaint into information, decision, execution, simultaneity and failure-cost demands. Identify which changed at the transition. Propose two discriminating variants and observe intended responses, not just completion. Preserve current game rules and avoid inventing a universal difficulty target.”
''',[2,7,11,18,26,30])

add(24,'Define what social presence is allowed to change',['S23'],r'''
## Primary anchor

Nintendo's Wonder interview describes online presence designed around low-pressure contact: other players can assist without attacking or obstructing, and connection occurs alongside solo play. The article separately describes local cooperation. The body was read; no multiplayer session was played. This is evidence of an intentional interaction boundary, not a universal recipe for competitive games. [Primary interview](https://www.nintendo.com/us/whatsnew/ask-the-developer-vol-11-super-mario-bros-wonder-part-4/).

## Original production problem

A social feature can increase the number of people visible while making the player's activity less comfortable. Another person's arrival may alter collision, available resources, camera behavior, task ownership or the ability to leave. Design those rights explicitly. “More social” does not specify which changes are welcome or what happens when the players want different things.

For a hypothetical shared practice space, make an interaction-rights table. Rows are actions such as observing, greeting, inviting, helping, moving a shared object and starting a challenge. Columns identify the actor, affected players, required agreement, visible consequence and reversal or exit. The table should expose accidental powers: for example, an observer who can restart another person's attempt merely by interacting with the same object.

Separate presence, invitation and commitment. Seeing someone nearby should not silently place both players in a shared task. Accepting an invitation should explain what changes and how to return. Joining a cooperative challenge can reasonably create obligations, but those obligations should be intelligible before the commitment. This is a design exercise, not a new account or messaging feature implementation.

## An arrival and departure test

Review a small state sequence: alone, another person arrives, invitation offered, accepted or declined, activity in progress, one person leaves, and the remaining person continues or recovers. For every transition, describe what each participant sees and controls. Include an invitation received while a settings screen is open and a departure during a shared action.

Ask two reviewers to explain the state independently from the presented evidence. If one thinks a task is shared and the other thinks it is private, investigate the invitation and ownership cues. A successful network connection does not settle this comprehension problem. Likewise, a clean disconnect log does not prove that the remaining player has a useful route forward.

Test decline and silence without treating them as failures. A player may enjoy social presence while preferring to practice alone. Repeated prompts, attention-grabbing notifications or rewards conditional on accepting every invitation can undermine that choice. Consider a quiet, understandable way to express availability rather than demanding constant responses.

## Genre boundaries

In a competitive SMASH match, opponents must be able to affect one another according to the approved combat rules. The Nintendo precedent therefore cannot justify removing damage or collision indiscriminately. Its useful lesson is to define the social contract for each context: competitive combat, observation, a lobby, or a possible future practice area. A change of context must make the change of rights clear.

In a cooperative survival game, shared resources may deliberately create interdependence. In a casual collection game, an interaction may be purely expressive. Review the intended relationship instead of imposing the same assistance model everywhere. A system that is friendly in one genre can erase important decisions in another.

## Failure signatures and acceptance

- **Presence becomes commitment:** arrival silently starts a shared task. Separate the states.
- **Unclear ownership:** one participant can reset or consume something the other believes is private. Review interaction rights.
- **Departure strands the partner:** a shared action has no understandable recovery. Add a defined continuation or exit.
- **Declining is punished:** ordinary solo preference creates repeated friction or hidden loss. Review the consent boundary.
- **Genre mismatch:** a friendly-presence precedent is applied to competitive rules without approval. Restore the contextual contract.

Accept a design when joining, declining, cooperating and leaving have clear consequences for every affected participant. Actual social comfort and reliability require appropriate player and runtime evidence. Neither was tested in this research.

## Claude prompt

“Map presence, invitation and commitment separately. Define who may change each shared state and how affected players understand or reverse it. Test arrival, decline, silence and mid-action departure. Preserve competitive rules; do not assume a low-pressure social precedent belongs unchanged in every mode.”
''',[6,8,17,20,28,30])

add(25,'Budget progression rewards by the decisions they unlock',['S24'],r'''
## Primary anchor

ArenaNet's Mastery introduction describes account-wide PvE progression that opens interactions and traversal possibilities, with tracks tied to world content rather than only small base-stat increases. The launch-era article body was read. Its PvE design is not evidence that equivalent unlocks belong in a competitive Roblox fighter. [Primary design account](https://www.guildwars2.com/en/news/reimagining-progression-the-mastery-system/).

## Original production problem

A reward can make a number grow without creating a new decision. Conversely, a small-looking unlock can alter access, pacing or competitive power dramatically. Classify proposed rewards by their player consequence before estimating how long they should take to earn. Useful categories include expression, access, convenience, knowledge and power, but a single reward can cross several boundaries.

Create a hypothetical progression ledger with three candidates: a cosmetic victory pose, access to a practice challenge and an upgrade that increases attack reach. Describe what each adds, what existing content it changes, who encounters its consequences and what testing it requires. The reach upgrade carries a different fairness obligation from the pose even if both occupy the same-sized inventory card.

For each candidate, write the decision it enables. A practice challenge might offer a new way to learn an existing hero. A cosmetic can let the player express a preference without changing combat. If the only explanation is “players need something to grind,” return to the experience design. The cost of obtaining the reward should follow a defensible role, not conceal a weak reward behind more repetition.

## Compare player states before tuning rates

Review a newcomer, an experienced player with limited time, a long-term collector and someone returning after an absence. These are hypothetical situations, not demographic findings. Ask what each can meaningfully do now, what the next goal communicates and whether a previous choice prevents participation with friends. Do not assume that a high balance or long play history indicates the same preferences.

Map prerequisites and opportunities to reconsider. If an unlock depends on another unlock, explain the relationship. If a choice is permanent, its consequences need especially clear presentation. If switching is allowed, verify that the cost or process does not surprise the player. This note specifies design questions; transaction authority and persistence belong to the engineering implementation and its actual tests.

Use a small paper comparison before building an entire economy. Give reviewers the current state, the possible rewards and the activities that lead to them. Ask what they would choose and why, and what they believe will change. An apparently popular reward may simply be the only one whose description is understandable. Separate preference from comprehension before turning the result into a production priority.

## Sustainable scope and SMASH constraints

An unlock creates maintenance work. New access may require content, tutorial references, localization and returning-player handling. A cosmetic requires animation, clipping, preview and actual delivery checks. Include these obligations in the reward's production budget so a large progression tree does not promise more supported content than the team can deliver.

For SMASH, research does not authorize changing the roster, approved movesets, timing or locomotion. A proposed progression reward that alters competitive capabilities must be surfaced as a design change, not slipped into a cosmetic or onboarding task. Keep paid and earned value understandable; do not manufacture urgency, obscure costs or treat increased spending as proof that the game is better.

## Failure signatures and acceptance

- **Reward without consequence:** more tiers repeat the same experience without a meaningful goal. Define the decision or expression value.
- **Hidden power category:** a reward presented as cosmetic changes reach, visibility or behavior. Reclassify and review it.
- **Prerequisite trap:** players commit before understanding what a choice blocks. Improve disclosure or reconsider the structure.
- **Content debt:** the unlock promises an activity whose production and maintenance are unplanned. Budget the obligation.
- **Rate-first balancing:** earning speed is tuned before the reward's role is understood. Resolve purpose first.

Pass the design review when reward consequences, prerequisite choices and maintenance obligations are explicit. Commercial sustainability, enjoyment and balance require evidence beyond this ledger. No prices, earning rates or player outcomes are established here.

## Claude prompt

“Classify each progression reward by expression, access, convenience, knowledge and power. State the new decision, affected player states and maintenance obligations. Review prerequisites and reconsideration before tuning earning rates. Preserve approved combat and avoid using spending or compulsory repetition as a proxy for quality.”
''',[3,8,20,23,26,30])

add(26,'Audit cohort age and funnel meaning before explaining drop-off',['S25','S26','C01'],r'''
## Source and community boundaries

Roblox documents retention cohorts by first-play date and delayed availability of later retention windows. Its funnel documentation explains that skipped steps can be filled automatically and device filters attach to the initial step. These details can change interpretation. [Retention guidance](https://create.roblox.com/docs/production/analytics/retention) and [funnel guidance](https://create.roblox.com/docs/production/analytics/funnel-events) were read; no dashboard account was accessed.

A [Reddit report](https://www.reddit.com/r/robloxgamedev/comments/1xcbr2g/player_retention_issues/) describes tutorial and stage-three departures, followed by a difficulty hypothesis and an author's description of an armed gate. This is an unverified anecdote. No game, telemetry or suggested fix was tested; it supplies a diagnostic question, not proof of cause.

## One documentation image inspected

The [official cohort example](Records/References/Roblox-Retention-Cohort-Example.png) shows weekly rows with later cells left as dashes. The triangular availability pattern makes observation-window differences visible. It is documentation data, not SMASH telemetry or an achieved benchmark.

## Original production problem

A chart can appear precise while answering a different question from the one the team asks. A recent cohort may not yet have reached the observation window. A funnel may summarize progression rather than preserve every attempted step. Before interpreting the shape, establish what population, time interval and event behavior produced it.

Write an observation-window receipt. Include the cohort's entry date, the requested outcome window, when the data was retrieved and whether that window has fully elapsed. An unavailable future observation is not zero retention. Keep incomplete cohorts separate from complete ones instead of allowing a visualization to imply that recent players already failed to return.

Next write a funnel semantics receipt. List each step, its trigger and the meaning of reaching it. In a hypothetical onboarding path, a later completion may be logged after a player bypasses a teaching area. If the platform fills earlier steps, the chart cannot prove the bypassed teaching actually occurred. Review the raw behavior or a dedicated measure appropriate to the question before calling the tutorial successful.

## Diagnose one drop-off without inventing its cause

For a reported stage-three departure, distinguish at least four explanations: an unclear objective, an execution barrier, a long repetition requirement and a technical interruption. Define the observation that would discriminate each. A participant who repeatedly aims at the wrong target needs a different revision from one who understands the task but is disconnected before completion.

Construct a proposed trace with entry, first meaningful action, relevant failure, retry and exit states. The exact event implementation must be reviewed by engineering, including current platform limitations and validation. Do not add arbitrary tracking to the live game. The goal is a compact decision-relevant record, not maximal collection or unnecessary personal detail.

Compare contexts deliberately. A mobile entrant who later changes devices may remain attributed to the initial funnel device under the documented behavior. That matters if a team is interpreting a device-specific barrier. Record the attribution rule and seek supporting evidence rather than concluding that all actions occurred on the labeled device.

## Use the community report carefully

The armed-gate description makes a difficulty-transition investigation plausible, but it does not establish that difficulty caused the departure. The comment suggesting an immediate reward is an intervention idea, not a measured remedy. Applying it before understanding the barrier could leave confusion or failure intact while merely attaching a reward to the same point.

This is the useful relationship between community and primary evidence: a report supplies a concrete concern; platform documentation explains what a measurement means; actual observation tests the causal story. None replaces the others. The same method can examine an arena fighter's first match, a tycoon's first upgrade or a puzzle game's first multi-rule stage.

## Failure signatures and acceptance

- **Incomplete equals failed:** a recent cohort is treated as having completed its return window. Check cohort age.
- **Funnel equals full trace:** automatic step completion is taken as proof of every action. Check semantics.
- **Device label equals every device used:** attribution is interpreted as continuous history. Preserve the documented boundary.
- **Plausible comment equals diagnosis:** a reward is added because one reply suggested it. Test the competing causes.

Accept an interpretation when its population, observation window and event semantics support the claim, and causal uncertainty remains visible. This study contains no measured SMASH or community-game results.

## Claude prompt

“Audit cohort age, observation completeness, step-filling behavior and device attribution before explaining this drop-off. Treat community suggestions as hypotheses. Propose the smallest discriminating observation, preserve unknowns and do not invent retention targets or improvements.”
''',[7,20,23,25,28,30])
