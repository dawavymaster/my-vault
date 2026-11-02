from pathlib import Path
import json
R=Path(__file__).resolve().parent;D=R.parent
def update(n,needle,replacement):
 e=json.loads((R/f'{n:02d}.json').read_text(encoding='utf-8'));p=D/e['file'];t=p.read_text(encoding='utf-8');assert needle in t,(n,needle);p.write_text(t.replace(needle,replacement,1),encoding='utf-8')

# Keep the shared source-derived capsule below its aggregate budget, including observations.
update(55,'The [official early layout image](Records/References/Fracture-Iteration-Official.jpg) was inspected as one still: grey structures flank a long dark central separation; a red bridge-like volume crosses near its upper end; green and brown outer masses distinguish the sides. The image supplies spatial context, not traversable dimensions, travel times or proof that a player can escape a particular attack.',
'The [official early layout still](Records/References/Fracture-Iteration-Official.jpg) shows grey structures around a dark central separation and a red crossing volume. No traversable dimensions, travel times or successful escapes were measured.')
update(56,'In the inspected concept, opposing vegetation and dryness flank a shared structural language; the central division is visually concentrated. A candidate that merely adds a green tree on one side and an orange lamp on the other may miss that relationship.',
'A candidate can preserve isolated props while losing the reference relationship between its regions. Ask whether the overall distribution, boundary and repeated architecture still serve the intended hierarchy, rather than rewarding a checklist of matching objects.')

update(57,'## Production failure cases',r'''## Distinguish intended uncertainty from an impossible check

Use this original review table before proposing a geometry change:

| Observation in an actual test | Competing explanation | Useful discriminating evidence |
|---|---|---|
| Player checks the balcony and is struck from the recess | Risky commitment or simultaneous unresolvable demand | Earlier sight/audio information and the time when each threat became actionable |
| Player repeatedly checks an empty decorative gap | Deliberate caution or false affordance | Whether the gap supports a legal opponent position and what the player believed |
| Flying profile ignores every ground check | Intended matchup advantage or route system bypass | Approved flight contract, objective access and grounded counter-opportunities |
| A camera change improves the view but the hit still feels unfair | Visibility improved while response remained unavailable | Current action state and authoritative event order |

The table does not prescribe a maximum number of threats. It forces the reviewer to show which uncertainty the environment intends and which ambiguity was introduced accidentally. A successful revision must preserve useful decisions elsewhere on the route.

## Production failure cases''')

update(59,'## Change management for clues',r'''## A compact knowledge dependency test

For the proposed outpost, draw an information graph on paper: the player recognizes the jam; understands the missing component; has a reason to search a particular area; obtains the component; observes the gate change. These are knowledge and action dependencies, not necessarily five separate rooms or text notes. Remove one information source at a time and ask whether another legitimate route still supplies the required understanding. If the player can bypass a clue, the later scene must either tolerate that knowledge state or provide an appropriate alternative.

This is a paper consistency exercise, not an executed player test. It is especially useful before recording dialogue: a line that assumes a single discovery order can be expensive to revise after several routes are supported. State-dependent delivery can be a candidate solution, but first check whether a simpler, order-independent line preserves the necessary meaning.

## Change management for clues''')

update(60,'## Connect maps to investigation',r'''## Separate instrument validity from design interpretation

Before collecting a larger dataset, define deliberately known cases: a person passes the entrance without seeing it; sees the entrance but chooses another route; enters while the relevant feature is disabled; and revisits after the feature changes. If all four collapse into the same event, the instrument cannot answer whether the feature was understood or used. Rename the metric to what it actually records, or change the event definition in a controlled test. Do not silently reinterpret old records after adding more detailed instrumentation.

The executed local fixture linked from the session lab only tests counting and filtering invented rows. It deliberately leaves these real observation questions unresolved. A production integration would still need an event-contract check, authorized data handling and representative scenarios before making player-facing decisions.

## Connect maps to investigation''')

update(62,'## Failure signatures and review gates',r'''## Preserve the intended genre rather than forcing choice everywhere

A tightly directed horror passage may intentionally offer no branching route while concentrating attention on one uncomfortable action. A racing segment may emphasize precise execution instead of a large choice of destinations. The absence of route alternatives is therefore not automatically a defect. Review whether the intended decision lies in timing, interpretation, resource use, commitment or a later consequence. If the sequence is deliberately authored as a brief transition, judge its clarity and pacing under that purpose instead of demanding an open-world structure.

This boundary prevents Claude from applying a useful exploration principle mechanically. The review question is whether the segment delivers its stated form of agency or experience, not whether every corridor contains multiple exits. Any change should preserve the genre's intended rhythm and existing game scope.

## Failure signatures and review gates''')
