from author import D,R
import json

def insert(n,before,content):
 p=next(D.glob(f'{n:02d} *.md'));t=p.read_text(encoding='utf-8');assert before in t
 t=t.replace(before,content+'\n\n'+before,1);p.write_text(t,encoding='utf-8')

insert(48,'## Production and performance implications',r'''## Worked paper conflict, not a gameplay result

For a deliberately simplified review fixture, name three possible responses: move left, move right and remain in place. Threat A is specified to permit left or right. Threat B is specified to permit only right. Their intersection retains right, but that is only a candidate response until the actual character state and route permit it. Add a third condition that blocks the right lane: the described combination now has no response in this limited model.

This exercise distinguishes a logical contradiction from a delivery question. It does not establish that an actual encounter has only three responses. A reviewer must check whether guarding, interruption, vertical movement or another approved option belongs in the real contract. Conversely, inventing an unapproved escape to rescue a flawed encounter is not a valid pass. The model should expose missing information before anyone adjusts timing or animation.''')

insert(49,'## Role absence and replacement',r'''## Worked policy comparison

| Proposed policy | Potential benefit | Failure case to investigate |
|---|---|---|
| Anyone can spend the whole cache | Fast response and flexible generosity | One person consumes another's needed reserve before they understand the choice |
| Each player has a protected share | Predictable minimum access | An absent player leaves useful supplies unavailable while the group struggles |
| Host approves each withdrawal | One clear decision owner | An inattentive or hostile host stalls routine play |
| Everyone approves each withdrawal | Explicit group agreement | Urgent action becomes a negotiation; one unavailable participant blocks progress |

These are hypothetical tradeoffs, not tested findings. A hybrid proposal should name which failure it addresses and what new complexity it introduces. For example, a protected minimum with voluntary transfer still needs an understandable transfer action and a departure policy. Do not quietly select a hybrid merely because it sounds balanced. The actual group's goals, encounter urgency and supported communication channels determine what needs testing.''')

p=next(D.glob('49 *.md'));t=p.read_text(encoding='utf-8')
t=t.replace('Selected relevant exchanges were read, not the entire thread.', 'The presented staff reply emphasizes teaching and cautions that extra exploration rewards can make exhaustive clearing feel compulsory. Selected relevant exchanges were read, not the entire thread.')
p.write_text(t,encoding='utf-8')

insert(52,'## Reopening rules',r'''## A worked obligation boundary

Suppose a fictional release candidate promises one usable ability and a short promotional clip. The ability's contact silhouette has been accepted in an authoring preview, while delivered interruption behavior is unknown. The clip currently shows only the accepted preview. The next obligation is to establish delivered behavior, not to infer it from the preview or discard the accepted silhouette.

If a new request adds a dramatic camera orbit, list the consequences: target visibility, camera return, interruption, spectator presentation and trailer honesty may need new review. The request may still be worthwhile, but its cost is broader than adding a camera keyframe. If the orbit is deferred, the release promise should not continue to advertise it. This keeps creative iteration possible while making scope changes concrete and reviewable.''')

insert(54,'## Optional mastery after closure',r'''## Worked end-state distinctions

| Observed presentation | Persistence evidence | Supported conclusion |
|---|---|---|
| Results are visible | No storage evidence supplied | The result is presented; saved progress remains unknown |
| Reward animation is interrupted | A verified completion record exists for this case | Presentation interruption need not imply loss; describe the actual verified scope |
| A rematch countdown starts | No affirmative choice recorded in the fixture | Investigate whether a new commitment is being made without clear consent |
| A teammate departs mid-objective | Mode rules are unspecified | Departure consequences cannot be promised or condemned without the contract |

The table is an original reasoning fixture, not a report of current SMASH behavior. It prevents the common shortcut of treating a visible animation as the storage system. It also keeps a legitimate team commitment separate from pressure to begin another one.''')

p=R/'finalize.py';t=p.read_text(encoding='utf-8')
t=t.replace('contextual communication and content prioritization. Accounts', 'contextual communication, content prioritization and the staff reply about teaching/cooperative rewards. Accounts')
p.write_text(t,encoding='utf-8')
print('Added four worked cases and narrowed the AMA source distinction.')
