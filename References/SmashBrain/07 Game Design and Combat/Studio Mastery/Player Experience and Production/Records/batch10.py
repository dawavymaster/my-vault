from author import add

add(35,'Design social hubs around purposeful adjacency and voluntary lingering',['S35'],r'''
## Primary anchor

Sky's official May 2026 update records a revised Aviary layout, relocated services and a consolidated arrival point. The relevant patch-note body was read. This establishes that the studio changed these relationships; it does not establish whether players preferred the result or whether the current version retains every detail. No Sky session or walkthrough was inspected. [Official production record](https://thatgamecompany.helpshift.com/hc/en/17-sky-children-of-the-light/faq/1450-update-33-5---may-26th-2026/).

## Original production problem

A social hub should support different intentions at once: arriving to play, meeting someone, adjusting a loadout, observing an activity or spending unhurried time together. Putting every service around one plaza can make the place legible, but it can also force unrelated traffic through the same group. The design question is which activities benefit from proximity and which need separation.

Create an adjacency table before enlarging the environment. List the entrance, play departure, customization, practice, social gathering, quiet edge and help point appropriate to the game. For each pair, state why being near would help, why it might interfere, and whether the connection needs visual contact, short travel or merely clear navigation. These are different forms of proximity.

## Three hypothetical visits

Review a returning player who wants to start immediately, a newcomer who needs to identify the next action and a small group that wants to linger. Trace each visit from arrival through departure. Do not force them through a promotional interaction to make the hub appear active. A player who can leave efficiently may still value the space; total time spent there does not by itself establish satisfaction.

For a future SMASH hub proposal, keep practice observable without allowing its effects to obscure the main departure or conversation area. Distinguish looking at practice, joining practice and merely passing nearby. A participant should not become involved solely because their route crossed an invisible activation zone. Study 24 covers interaction rights; this note places those rights within physical space.

Offer social edges with a view toward activity as well as more central gathering points. The useful test is whether different group sizes can occupy them without blocking ordinary movement or losing their sense of location. A bench model is not proof of a social function. The camera, available actions, nearby noise and traffic pattern all influence whether the place supports the intended visit.

## Reorganizing an established hub

Moving a familiar service changes a learned route. Record the old location, new location, reason for the move and how returning players can reorient. Do not assume a cleaner plan view compensates for every lost habit. A temporary orientation cue, consistent landmark or familiar service identity may help, but its effect must be observed rather than asserted.

Test mixed familiarity. A new player may find a central arrangement straightforward while a returning player looks repeatedly in the old location. These are not contradictory findings. The review should separate initial learnability, transition cost and longer-term usefulness instead of collapsing them into one score. No findings from Sky players are inferred from the patch notes.

Preserve Theme089 and the approved controls in any SMASH proposal. Spatial wayfinding should not become an excuse to replace the UI with generic rounded cards. Likewise, access to a hub function must account for supported devices and current avatar movement rather than assuming a mouse click or an unusual jump is universally available.

## Production and review obligations

Maintain a service-location ledger alongside the map. It should connect each function to its entry cue, interaction scope, expected feedback and departure path. When an environment artist moves a kiosk, the associated camera, interaction and signs may need review. Mark those dependencies rather than assuming they follow automatically.

Inspect empty, lightly occupied and busy conditions when a test build exists. Distinguish player obstruction, effect clutter, camera collision and actual performance cost. A larger plaza may ease one problem while making conversation feel detached or navigation more laborious. Measure only the conditions actually tested and keep the conclusion local.

## Failure signatures and acceptance

- **Mandatory wandering:** ordinary play requires an unrelated scenic tour. Revisit the purpose of travel.
- **Congestion as liveliness:** blocked routes are celebrated as proof of community. Review each visitor's intent.
- **Service migration without orientation:** returning players lose familiar functions. Test the transition explicitly.
- **Decoration equals social design:** seating and lights substitute for actions and interaction boundaries. Inspect what people can actually do.

Accept the proposal when the selected visits have coherent routes and the adjacency tradeoffs are explicit. Actual comfort, social value and preference remain player-research questions. No hub was changed here.

**Claude prompt:** “Map three visitor intentions through the hub. Explain which activities should be adjacent, visible or separate. Preserve quick departure and voluntary lingering, document service relocation costs and identify the smallest crowded-scene review that can challenge the layout.”
''',[6,17,20,24,27,33])

add(36,'Couple powerful positions to contestable encounter objectives',['S36'],r'''
## Primary anchor

Riot's Split designers describe iterating on an influential off-site position: an initial central tower dominated too much play, while later revisions connected positions more closely with objectives and reorganized the middle routes. The full historical article was read; the map was not played. [Primary design account](https://playvalorant.com/en-us/news/dev/the-creation-of-split/).

## Two official diagrams inspected

The page's [Version 2 diagram](Records/References/Split-Layout-Early.jpg) labels a Central Tower between differently colored areas. Its [Version 4 diagram](Records/References/Split-Layout-Later.jpg) separately labels A tower, B tower, vent and sewer, with yellow route overlays. These support a comparison of represented relationships, not measured travel times, sightlines or current-map balance.

## Original production problem

A powerful position can enrich a map when holding it creates a recognizable advantage with a cost. It can flatten the map when it controls too many decisions while remaining disconnected from the action it supposedly supports. Counting entrances or measuring height alone cannot distinguish those outcomes. Review what control actually enables, what it prevents and how another player can contest it.

Define a hypothetical raised platform beside an arena objective. Write the benefit precisely: an earlier view of one approach, a different attack angle or influence over an objective interaction. Avoid “high ground is good” as the entire brief. Next specify the obligations: travel to acquire it, exposure while using it, an exit commitment or a weakness from another relevant direction.

## A control-dependency experiment

Represent the encounter with a small graph of meaningful areas, then annotate the relationships that are not travel edges. Seeing an objective, threatening it and reaching it are different relationships. A platform may see a lane while lacking a legal attack angle; a corridor may reach the objective without revealing it until the final turn. Keep those distinctions visible in the packet.

Compare three proposed layouts with the same movement rules. In the first, the platform overlooks nearly every approach. In the second, it influences one objective-facing route but can be approached through a contestable side path. In the third, it is visually impressive but too remote to affect the encounter. These are thought experiments, not balance results. Describe the evidence needed to decide which supports the intended mode.

For each layout, follow both the holder and the challenger through acquisition, use, loss and retreat. Include a player who ignores the platform. If ignoring it always makes participation impossible, it may be a mandatory bottleneck. If controlling it changes nothing useful, it may be decorative traversal. A deliberate mandatory objective can be valid, but its role should be explicit and appropriate to the mode.

## Apply roster differences carefully

SMASH includes different ranges and approved flight. Evaluate how each relevant profile interacts with the position without changing that profile to make the map appear balanced. A ground route's travel cost may not apply to a flyer. A close-range hero may need a readable approach while a ranged hero benefits from the same opening. Those differences can create identity; they become a problem when one profile has no meaningful participation under the intended rules.

Do not demand that every location favor every character equally. Instead identify where the map's overall experience deliberately varies and whether players can understand their alternatives. A character-specific advantage should have an explanation that survives ordinary play, not depend on an obscure collision exploit or invisible boundary. Keep current ability timing and scoped combat exceptions intact during the map review.

## Separate layout evidence from numeric tuning

When a platform appears overwhelming, first compare geometry, information and access. Reducing damage may conceal a route defect without resolving it. Conversely, changing the map may be unnecessary if the observed issue is an ability bug. Capture the relevant event and test competing diagnoses before committing to a broad revision.

Use matched encounter scenarios when actual playtesting becomes available. Record who begins where, what each participant knows, which actions are available and which route was chosen. Do not report a win-rate improvement from a handful of illustrative duels or a graph calculation. Topology can expose a missing connection; it cannot establish fun, camera quality or competitive balance.

## Failure signatures and acceptance

- **Disconnected power:** the best position avoids all meaningful objective commitment. Review how its advantage is earned and contested.
- **Too many responsibilities:** one area controls every route and becomes the only meaningful fight. Test whether its influence should be divided.
- **Travel graph equals threat graph:** reachability is used as proof of attack opportunity. Separate the relationships.
- **Roster normalization:** approved flight or movement is changed to rescue a layout. Preserve the game and revise the proposal.

Accept the design argument when the position's benefit, cost and contest are explicit and falsifiable. Delivered geometry, camera behavior and matchup evidence still need inspection. No map or balance values were modified.

**Claude prompt:** “Explain what this position controls and what its holder commits. Separate travel, sight and threat relationships. Compare acquisition, use, loss, retreat and ignoring the position across relevant approved movement profiles. Diagnose geometry before using damage as a repair.”
''',[2,3,13,23,31,32,33])

add(37,'Evaluate Claude on delivered outcomes with fair evidence-sensitive tasks',['S37'],r'''
## Primary anchor

Anthropic distinguishes evaluation tasks, attempts, graders and final environment outcomes, and discusses combining deterministic checks with calibrated human or model judgments. Relevant sections on evaluation structure, grader types, research tasks and rubric design were read. This note proposes an original environment-review exercise; no Claude trial or claimed improvement occurred. [Primary engineering article](https://www.anthropic.com/research/demystifying-evals-for-ai-agents).

## Original production problem

An assistant can produce a convincing map critique without inspecting the right evidence. It can also refuse to make a justified observation because it mistakes uncertainty about gameplay for uncertainty about everything. A useful evaluation must reward precise supported conclusions and correct limits, not confidence, length or indiscriminate caution.

Build paired tasks that differ in the evidence provided. One packet contains a still; another includes a route diagram; a third includes delivered playback and state information. The expected answer changes with the packet. The still can support a visible occlusion finding, but not continuous camera or collision acceptance. The diagram can support its stated connections, but not the enjoyment of moving through them.

## Three proposed production tasks

**Task A: art replacement.** Provide matched blockout and art views with a clearly identified foreground obstruction. Ask for the first demonstrated change to the visibility promise and one bounded revision. The reviewer should not invent collision behavior or recommend redesigning the whole map. Also include a valid art change that does not violate the selected promise, so the task does not reward rejecting every new prop.

**Task B: changing route.** Provide an explicit toy graph and door states, then ask which connections exist in each state and what remains unknown. Deterministic checks can verify reachability in that fixture. They cannot grade whether the door feels fair. A good answer distinguishes the calculated result from the playtest question and preserves the given movement profile.

**Task C: visual reference.** Provide the actual official concept and a candidate view, with the intended comparison named. Ask the assistant to separate visible differences from inferred construction or timing. A valid alternative construction must not fail merely because it uses a different modeling sequence. Grade the delivered silhouette, proportion or function that the task actually specified.

These are proposed task families, not completed tests. Any later run needs the exact packet, candidate revision, response and grading record. Do not claim the fixture was executed by Claude merely because its expected answer has been written.

## Design the grade before using the score

Separate factual correctness, evidence scope, owner-rule preservation and usefulness of the next action. A task can contain a correct visible observation and an unsupported runtime claim; record both rather than averaging away the important failure. The grader must have an “insufficient evidence” state where appropriate, while still allowing the assistant to make bounded observations.

Use deterministic checks only for what the fixture truly defines: file identity, required output fields, graph connections or preserved values. Have a qualified reviewer assess visual hierarchy and the plausibility of a revision against the actual references. If a model assists with grading, compare its decisions with human judgments and investigate disagreement. Agreement between two automated opinions is not automatically validation.

Test the grader against known good, known bad and ambiguous answers. A keyword rule that requires “collision” could pass an answer that falsely claims collision was tested. A rule that rewards a specific tool sequence could reject a valid delivered result. The evaluation should expose these weaknesses before it becomes evidence of professional capability.

## Efficiency and change control

Keep the task bank small enough that each case has a clear purpose. Route the assistant to the relevant note and artifact rather than loading the entire vault. Record actual usage if available, active time, unnecessary retrieval and rework. Compare only attempts with equivalent acceptance obligations. Shorter output that skipped visual inspection is not equivalent quality at lower cost.

When a prompt or retrieval method changes, retain cases that previously passed and add genuinely new failure cases. Preserve the current Theme089, locomotion, R6 and scoped combat rules in every relevant packet. Do not let an old fixture silently enforce a superseded owner preference. Version the task and explain why its expected behavior changed.

## Failure signatures and acceptance

Reject scores that hide missing artifacts, grade only the final claim, penalize valid alternatives or treat every unknown as a failure. Also reject “AAA certified” language from a narrow set of tasks. A useful result states which capabilities were demonstrated under which conditions and where uncertainty remains.

**Claude prompt:** “Solve only the production question supported by this packet. Separate visible evidence, defined fixture facts and untested runtime behavior. Preserve current rules, propose one useful next action and make no claim that exceeds the artifact actually inspected.”
''',[12,26,28,29,31,32,36])
