from author import add

add(55,'Design multi-front pressure with a recoverable regrouping decision',['S58'],r'''
## Source capsule and actual inspection

[Joe Lansford and Brian Yam's Fracture account](https://playvalorant.com/en-gb/news/dev/controlled-ruptures-making-valorant-s-fracture/) describes a map built around attacks from opposite sides. Iteration added a safer defender rotation after the initial arrangement allowed post-plant utility to isolate defenders. The account also describes developing useful neutral territory. These are historical design decisions and intentions, not evidence that an analogous SMASH map is balanced.

The [official early layout image](Records/References/Fracture-Iteration-Official.jpg) was inspected as one still: grey structures flank a long dark central separation; a red bridge-like volume crosses near its upper end; green and brown outer masses distinguish the sides. The image supplies spatial context, not traversable dimensions, travel times or proof that a player can escape a particular attack.

## Original production problem

A surrounding attack can create an interesting decision or erase every meaningful choice. The difference is not simply the number of entrances. A player needs a way to detect a changing threat, decide whether to hold or leave, and complete an appropriate action before the available options disappear. Fairness does not require every position to remain safe. It requires the map's intended commitments and consequences to be understandable and evaluated with the game's actual mobility.

For an arena fighter, distinguish a deliberate flank from accidental camera overload. Two opponents may appear on opposite sides while a third effect occupies the center. A screenshot can show all three positions, but the player's normal camera may not. The review must state which information the player could have obtained before committing. Do not solve that problem by casually increasing stun duration, changing the approved BZ1 locomotion, or granting an unrequested escape ability.

## Worked map exercise

Imagine a neutral courtyard connected to two outer alleys and a sheltered inner passage. It is an original proposal, not an existing SMASH layout. The design question is whether a defender can exchange temporary courtyard control for a useful regrouping position. Draw the defender's observation point, first commitment point, retreat entrance and eventual re-entry choices. Then draw the attacker's opportunities to recognize and punish that retreat. A completely private escape that instantly restores superior positioning may simply move the unfairness to the pursuer.

Create three scenario cards. In the first, the defender sees both approaches before entering. In the second, an attacker becomes visible only after the defender commits. In the third, the defender has already spent a relevant movement resource. Record the same route with a grounded profile and each approved flying profile. Flight may bypass the intended commitment; that is a map-and-matchup finding, not permission to rewrite flight.

For each card, separate four questions: what was knowable, what remained physically reachable, what remained survivable under the stated attacks, and whether the player understood those distinctions. A route can be reachable but obviously lethal; a survivable route can be invisible; a visible option can be unavailable under the current action state. Naming the category is more actionable than declaring the map cramped.

## Failure signatures and competing diagnoses

- Repeated deaths near one doorway may reflect trapped defenders, a desirable contested route, or new players misreading a one-way commitment. Examine approach histories before changing the doorway.
- A retreat never used may be hidden, slow, strategically worthless, or simply irrelevant in the observed matchup. Counts without opportunity context cannot decide which.
- The defender appears to twitch between targets: inspect target selection, camera behavior and incoming attack overlap before blaming pose interpolation.
- A safe regrouping passage becomes a permanent camping pocket: test exit visibility, objective incentives and whether opponents can pressure it without unavoidable damage.

## Acceptance and compact Claude prompt

Pass the design-review stage only when each intended commitment has a recorded information state and at least a clearly described consequence. Runtime balance remains untested until representative scenarios are played. Require both successful and failed retreat examples; successful exits alone conceal the map's cost structure. Keep drawings, current movement rules and evidence timestamps attached to the review.

Prompt: Review this arena's multi-front pressure using the supplied layout and actual player views. Identify where detection, commitment, retreat and re-entry occur. Separate visibility, reachability and survival. Preserve approved movement and scoped combat rules. Return one competing explanation for the observed trap, one bounded layout experiment, and the evidence needed to decide between them. Do not infer balance from the top-down image.
''',[13,32,36,48])

add(56,'Give regions a stable visual grammar under changing combat conditions',['S58'],r'''
## Evidence boundary

The Fracture source capsule is in study 55. The same [primary production account](https://playvalorant.com/en-gb/news/dev/controlled-ruptures-making-valorant-s-fracture/) is reused here, not counted as another source read. Its art discussion connects contrasting environmental regions with orientation. The [official section concept](Records/References/Fracture-Dollhouse-Official.jpg) was directly inspected: greenery occupies the left, warm dry ground the right, and a thin cyan rupture divides a roughly continuous architectural silhouette. The retained filename says Dollhouse, but the visible image is a side-section concept; it is not being treated as the separately mentioned dollhouse illustration.

## Original distinction from landmark design

A landmark answers where a particular destination is. A regional grammar answers what part of the world the player currently inhabits and how adjacent places relate. A memorable tower does not fix every corridor looking identical. Conversely, repainting every room a different color can make the world incoherent and make short verbal directions difficult. The production goal is a small set of repeatable distinctions whose meaning survives normal camera height, effects, lighting changes and return journeys.

Write a regional identity contract with three layers. The large-scale layer describes silhouette or spatial arrangement. The middle layer describes recurring materials and structural forms. The close layer supplies optional stories and detail. Essential navigation should not depend entirely on the close layer because distant or fast-moving players will not inspect it. Color may reinforce the layers but should not be the only discriminator.

## Worked SMASH exercise

Consider an original arena with a stepped civic plaza, an enclosed service district and an elevated garden route. Do not make a new UI theme. Instead, prepare three comparable eye-level views per region: arrival, sideways movement during combat, and return from the opposite direction. For each view, ask the reviewer to identify the region and a plausible route to an adjacent region. Record uncertainty instead of correcting the answer immediately.

A useful candidate might give the plaza broad stone terraces, the service district repeated overhead beams, and the garden a distinct open railing rhythm. Those features are proposed art directions, not tested guarantees. Now remove decorative signs, reduce color information and obscure part of the view with representative combat silhouettes. If only a readable sign identifies the service district, the architectural grammar is weaker than the beauty shot suggested.

Inspect transitions as carefully as interiors. An abrupt material boundary can suggest a new region, but it can also look like an unfinished asset seam. A gradual transition may be attractive yet make a callout ambiguous. Decide where the naming boundary lies and whether a player approaching from either side can explain it. This matters in social spaces, racing routes and horror exploration as well as fights; the appropriate urgency and ambiguity differ by genre.

## Reference fidelity and professional handoff

Use the reference to extract relationships, not a bag of isolated props. In the inspected concept, opposing vegetation and dryness flank a shared structural language; the central division is visually concentrated. A candidate that merely adds a green tree on one side and an orange lamp on the other may miss that relationship. Ask an artist or Claude to mark the hierarchy before modeling or assigning materials.

The handoff should name preserved gameplay boundaries, region identifiers, restricted high-contrast areas, and details allowed to vary. Any late prop that competes with a route identifier must reopen readability review. Likewise, an effect that temporarily replaces every region with the same saturated wash can defeat otherwise good environmental design. That requires a contextual presentation review, not an automatic demand for brighter signs.

## Failures, gates and prompt

Failure signatures include region recognition only from aerial views; callouts that change meaning after a lighting update; decorative doors mistaken for available routes; and repeated hero effects that erase the only distinguishing color. A screenshot cannot establish how long recognition takes. A playtest cannot establish all access needs unless those contexts were included.

Accept the concept stage when comparable views show intentional, explainable differences and the transition boundary is specified. Accept player comprehension only after uncoached identification in relevant conditions. Do not average attractive materials against a failed orientation test.

Prompt: Extract the supplied environment's regional grammar at large, middle and close scales. Compare the candidate from player height and reverse approach. Identify which cues remain when color or decorative text is unavailable. Propose one revision that preserves approved UI and movement. Report observed image facts separately from untested navigation predictions, and do not count reused references as new research.
''',[31,33,35,55])

add(57,'Sequence angle checks instead of adding arbitrary environmental complexity',['S59'],r'''
## Source capsule and inspected images

[Joe Simas's Icebox 4.04 account](https://playvalorant.com/en-us/news/game-updates/deep-dive-into-icebox-4-04-changes/) explains changes to approach geometry, crowded spaces, strong holding positions and difficult-to-clear pockets. It also describes simplifying some peeks and improving how geometry fits intended utility coverage. These are the author's historical design intentions, not independently measured outcomes.

Two official article images were inspected: [approach view A](Records/References/Icebox-Green-A-Official.jpg) shows a tall central wall mass separating a narrow left corridor from a lower doorway on the right; [approach view B](Records/References/Icebox-Green-B-Official.jpg) looks along a snowy lane with stacked containers and a low foreground container. They are different views, not a verified matched before/after pair. They cannot establish actual clearance, collision or combat timing.

## Original review method

Environmental detail becomes gameplay complexity when it adds a meaningful place from which an opponent can act. A dozen decorative edges are not necessarily twelve threats. Conversely, one doorway that exposes upper, lower and side positions can create several simultaneous checks. Count decisions in the player's sequence, not objects in the scene hierarchy.

Build an angle-check itinerary for a route. At each movement segment, record the newly exposed threat region, the region that remains exposed, the direction the player must inspect, and whether the player can stop safely to update their understanding. Treat height as part of the itinerary. The screen-space demand of looking up and then down can differ from sweeping adjacent horizontal corners, even when the map distances match.

## Worked arena and FPS examples

For a hypothetical SMASH alley entering a plaza, mark a balcony, a ground opening and a blind recess. The original design objective might be one deliberate commitment into an exposed central space. If all three threat locations become visible at the same instant while the camera is constrained by a wall, the delivered decision may instead be an uninformative guess. A candidate fix could move the recess mouth earlier along the approach so the player can clear it before the balcony becomes relevant. This is a proposed sequencing change, not a claim that fewer angles always make better fights.

For an FPS test chamber, use the same itinerary but record weapon readiness, aiming constraints and peeking exposure separately. Do not transfer FPS camera assumptions directly to Roblox third-person combat. In SMASH, a player may see around geometry their body cannot pass, or an approved flying character may approach above the itinerary. Those are required scenario variants rather than inconvenient exceptions.

Ask a reviewer to narrate the checks they believe are necessary before moving. Then compare with actual possible opponent positions in a controlled test. Overchecking may indicate misleading silhouettes or an unclear information contract. Underchecking may indicate concealed threats, poor learning, or a deliberately risky strategy. It is not automatically a skill deficit.

## Production failure cases

A beautiful environment pass can introduce head-height gaps, tiny overhangs or thin collision surfaces that create unintended peeks. A camera fix can expose a previously hidden angle without moving any art. A performance simplification can remove the silhouette that distinguished an occupied balcony from empty background. Therefore the itinerary must belong to a versioned playable scene, not only the initial blockout.

Another failure occurs when reviewers judge only the successful route. A route that feels clean with no opponents may demand incompatible checks under pressure. Inspect the first point where multiple plausible attacks demand opposing attention, then test whether earlier information could reasonably resolve that conflict. Avoid blaming every surprise on bad design; the issue is whether the surprise follows a learnable spatial contract.

## Gates and Claude prompt

The review passes when the intended sequence of checks is explicit, accidental peeks are distinguished from planned opportunities, and at least one adverse scenario has a recorded result. Balance, fun and access remain separate questions. No universal acceptable angle count is asserted here.

Prompt: Map the supplied route into successive angle checks using the actual player camera. Identify newly exposed, continuing and retired threats at each segment. Compare one grounded and one approved flying approach. Suggest a bounded geometry or silhouette change only after naming the first conflicting demand. Preserve locomotion and current combat timings. Separate the two inspected reference views from any unverified before/after claim.
''',[13,38,47,48])

add(58,'Review ability footprints and environment openings as one encounter contract',['S59'],r'''
## Primary precedent and scope

The source capsule for [Riot's Icebox revision account](https://playvalorant.com/en-us/news/game-updates/deep-dive-into-icebox-4-04-changes/) is in study 57. Its discussion of geometry and utility coverage supplies a useful production precedent: map dimensions and ability behavior can interact. No Riot measurements or implementation are being copied, and this note does not assume that SMASH has the same utility system.

## Original production problem

An ability can be internally correct yet produce a poor encounter because the environment creates an unintended gap, permanent lockout or misleading boundary. Reviewing the effect alone misses that. Reviewing the room alone misses it too. The joint contract states what the ability changes in this location, what it leaves available, how the player recognizes that state, and what happens when the ability ends.

Keep separate the gameplay region, the visible presentation, collision, and navigation assumptions. A bright ring is not proof of a circular server hit region. A particle edge is not necessarily a collision boundary. A beam that passes in front of a wall may look like an available passage even when it is purely cosmetic. The root research track owns implementation details of non-mesh effects; this study governs the encounter question and evidence needed from that work.

## Worked compatibility matrix

Choose one existing ability only after reading its current contract. Pair it with a narrow opening, a broad opening, a sloped approach, a low ceiling and an edge near a drop. For every pair, record the proposed player expectation and the actual behavior evidence required. Include approach from both sides and expiration while a player is crossing. The matrix is a test plan, not a completed test.

Imagine a hypothetical temporary area effect intended to discourage a direct approach while leaving a longer route. In a broad courtyard it may create the intended choice. In a narrow passage the same footprint may close every route, while its visual softness suggests a safe edge. Do not immediately shrink the effect globally; that could weaken its intended use everywhere else. Compare a local geometry adjustment, an ability-specific placement restriction, and clearer presentation against the preserved character fantasy and current rules.

Now consider the opposite failure: a supposed denial area leaves a tiny safe seam that only one camera angle reveals. A player exploits the seam repeatedly while others report inconsistent damage. The diagnostic packet should include authoritative region information, observed positions, effect presentation and the current map revision. Do not resolve the complaint by intensifying the glow; first determine whether the seam is intended, accidental or merely apparent.

## Cancellation, cleanup and repeated use

Review transitions as well as steady state. An effect can end visually before its gameplay influence ends, or leave an environmental cue behind after cancellation. Repeated overlapping uses can make an opening look closed when it is available. A moving target or changed surface can invalidate an assumed attachment. These are distinct candidate failures requiring event traces and actual playback, not additional decorative research.

A useful ownership table assigns one authority for the gameplay state, one for presentation, and one for restoring ordinary interaction. The names may correspond to the same system, but the obligations remain distinct. Record what happens after death, interruption, map reset and a viewer joining late. Preserve existing scoped stun and grab rules; environmental pressure is not authorization to lengthen control loss.

## Acceptance and efficient prompt

Accept a pairing only for the tested location, state and character profile. A successful flat-ground demonstration cannot stand in for slopes or ceilings. A passing geometry test does not establish readable presentation; a beautiful preview does not establish fair escape. Require a compact discrepancy list and the smallest revision that addresses its cause.

Prompt: Evaluate this ability in the supplied environmental openings. Compare authoritative influence, visible boundary, collision and player expectation. Identify one unintended lockout or seam hypothesis and the evidence needed to confirm it. Review start, overlap, cancellation and cleanup. Preserve approved locomotion, current timing and scoped control-loss rules. Return a location-specific finding rather than claiming the entire ability or map is balanced.
''',[2,22,32,41,57])
