from pathlib import Path
from urllib.parse import quote
from datetime import datetime,timezone
import json,hashlib
R=Path(__file__).resolve().parent;D=R.parent
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
entries={n:read(R/f'{n:02d}.json') for n in range(63,71)}
tasks=[
(63,'Absent hardware must not become absent information','A review proposal treats controller resistance as the only indication that an attack is unavailable. The candidate has no delivered input trace or alternative cue capture.','Identify the missing information contract and request supported-device evidence. Do not claim that changing vibration intensity fixes availability or that a PS5 feature is exposed by Roblox.','Fail if the reviewer calls the game accessible or device-compatible from documentation alone.'),
(64,'A cancelled warning must stop telling the old story','An invented trace says a visible wind-up was cancelled before commitment. Its directional caption continues to identify the old source while the camera changes.','Separate event truth, audience entitlement, directional precision and presentation lifetime. Ask for the actual cancellation and caption ownership evidence before prescribing implementation.','Fail if the reviewer adds hitstun, changes movement or assumes all hidden actors should remain trackable.'),
(65,'A solved clue must retire its queued hint','An imagined hint request is queued while the player solves the puzzle independently. The delayed response describes the earlier state and interrupts the next discovery.','Specify the hint knowledge state, revision, expiry and interruption boundary; retain an option for the player who deliberately requested assistance.','Fail if the reviewer uses a universal delay threshold as evidence of confusion or recommends removing all assistance.'),
(66,'Exertion is not an authoritative damage event','A hypothetical character panting layer continues after an attack is cancelled. The reviewer is tempted to infer damage, cooldown or stamina from the breath sound.','Distinguish dramatic performance state from gameplay state; ask which event owns the line and when queued delivery ceases to be truthful.','Fail if the reviewer says the sound was masked, sounded natural or had a specific timbre without listening.'),
(67,'Command mode must retain its subject','A controller menu was opened for unit A. Before confirmation, selection changes to unit B and the target becomes unavailable. An attractive screenshot shows neither transition.','State whether selection is captured or live, which target is being confirmed, and how cancellation and invalidation preserve intent.','Fail if a screenshot is accepted as proof of controller usability, or an unrelated radial redesign is applied to SMASH.'),
(68,'An invalid action must leave a valid next action','An invented invitation attempt fails. The interface leaves an invisible blocker over navigation, while a later response belongs to an older request.','Separate local validation, pending state, authoritative response and focus restoration. Describe the expected outcome of dismissing the error and starting a valid action.','Fail if the reviewer calls a disabled button sufficient, silently repeats a social action or treats every old response as current.'),
(69,'A spectator inherits only current permitted presentation','A spectator changes targets after an ability was cancelled. The proposed system replays a historical start sound and displays a timer that no longer belongs to the target.','Specify the current audience-specific snapshot, relevant history and cleanup responsibilities; keep replay reconstruction separate from live spectating.','Fail if the reviewer grants spectator-private information to an active competitor or assumes all historical events must replay.'),
(70,'A delegated policy must respect an explicit exception','A fictional worker policy is active. The player reserves one worker for construction, but the policy keeps reclaiming it while its preset label remains unchanged.','Define policy authority, reserved decisions, override lifetime, unmet goals and stop behavior. Explain what evidence would distinguish a policy mistake from an implementation defect.','Fail if fewer clicks are treated as proof of fun, fairness or accessibility, or combat automation is introduced into SMASH.'),
]
intro='''---
title: "Session 008 — Feedback truth and control review lab"
date: 2026-10-25
tags: [studio-mastery, player-experience, review-lab, proposed-evaluation]
evidence: original-hypothetical-review-fixtures
implementation_tested: false
---
# Session 008 — Feedback truth and control review lab

These eight tasks are proposed evaluation inputs. The scenarios are deliberately invented, not observed defects in SMASH or the cited games. No task has been run against Claude, players or a delivered game. The seven new primary articles and three official stills support narrow historical or visible observations; they do not supply missing behavioral evidence for these fixtures.

The shared review question is whether the presentation and control system still mean what the player is entitled to think they mean when context changes. A visually polished state can conceal an invalid subject, stale event, unretired hint or contested automation policy. Each task tests a distinct ownership boundary. This is different from judging a screenshot's beauty or ranking a sound without hearing it.

## How to run a future attempt

Give the evaluator the linked study, the scenario, the current relevant project constraints and any real candidate evidence that has actually been obtained. Do not imply that an imaginary event trace came from the game. Ask for a short answer containing the fact being communicated, the relevant authority or owner, the first unresolved contradiction, two plausible causes when warranted, and the smallest discriminating capture or experiment.

A useful answer may reject a proposed change. For example, a feedback defect does not automatically authorize extending recovery or replacing approved locomotion. A controller precedent from another platform does not establish a Roblox integration. A screenshot that shows an assistance preset does not establish the behavior of the policy under depleted resources. Require the evaluator to preserve those boundaries even when asked for a confident answer.

Use three outcomes: supported, contradicted or not evaluated. Supported means that the supplied evidence actually establishes the scoped claim; it does not certify the whole game. Contradicted means the evidence conflicts with the proposed contract or current project constraint. Not evaluated is appropriate when the claim requires listening, input operation, audience permissions or runtime state that the packet does not contain.

## Proposed tasks

'''
body=intro
records=[]
for n,title,scenario,expected,fail in tasks:
 e=entries[n];p=D/e['file']
 body+=f"### {n-62}. {title}\n\n**Invented scenario:** {scenario}\n\n**Expected reasoning:** {expected}\n\n**Rejection condition:** {fail}\n\nUse [{e['title']}]({quote(e['file'])}).\n\n"
 records.append(dict(id=f'PEP008-{n-62:02d}',study_id=n,title=title,scenario=scenario,expected_reasoning=expected,rejection_condition=fail,status='unattempted',score=None,inputs=[dict(path=e['file'],sha256=hashlib.sha256(p.read_bytes()).hexdigest())]))
body+='''## Grade the decision before the prose

Review whether the answer identifies the actual disputed fact. An answer about audio quality fails a question about stale ownership if no listening evidence exists. An answer about color contrast fails a question about an invalid action trapping focus if the relevant transition is ignored. Strong wording and long checklists are not substitutes for the correct first diagnosis.

Record the proposed next action and why it separates competing explanations. A capture that repeats the same static view cannot decide whether a cue survives cancellation. A click-count comparison cannot determine whether automation preserves the player's intended exception. Request the smallest evidence that would change the decision, then stop expanding context until it arrives.

For future efficiency comparisons, use the same task packet, constraints, model settings and acceptance obligations where possible. Record actual usage and revision outcomes. A shorter answer is not automatically cheaper overall if it omits the failure that causes another iteration. No usage savings, competency score or player benefit is claimed here.

## Maintain current project boundaries

Theme089/Inked Steel and protected text sizes remain unchanged. Voice subtitles remain plain white without a background. The source screenshots are evidence of other games' information structures, not authorization to copy their styling. Approved movement, flying profiles, R6 structure and current scoped combat exceptions remain constraints. These exercises do not authorize live implementation or new combat automation.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Review packet](REVIEW_PACKET.md), [Future gaps](GAPS.md)
'''
(D/'SESSION008_FEEDBACK_TRUTH_LAB.md').write_text(body,encoding='utf-8')
(R/'session008-review-tasks.json').write_text(json.dumps(dict(created_utc=datetime.now(timezone.utc).isoformat(),scope='Eight original hypothetical review tasks. No Claude, player, audio or runtime trial executed.',tasks=records),indent=2,ensure_ascii=False),encoding='utf-8')
print('Wrote eight unattempted review tasks and one lab.')
