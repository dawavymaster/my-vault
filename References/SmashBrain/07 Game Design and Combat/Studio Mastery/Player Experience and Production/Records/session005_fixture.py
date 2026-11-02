from pathlib import Path
from datetime import datetime,timezone
import json

R=Path(__file__).resolve().parent
def present(events):
    seen=set();out=[]
    for e in events:
        key=(e['action'],e['cue'],e['listener'])
        if key not in seen:out.append(e);seen.add(key)
    return out

def event(action='a1',cue='begin',listener='self',phase='predicted'):
    return dict(action=action,cue=cue,listener=listener,phase=phase)

cases=[
 ('same_contract_repeated',[event(),event(phase='confirmed')],1),
 ('two_legitimate_actions',[event(),event(action='a2')],2),
 ('different_cue_same_action',[event(),event(cue='impact',phase='confirmed')],2),
 ('different_listener',[event(),event(listener='observer',phase='confirmed')],2),
]
results=[]
for name,events,expected in cases:
    output=present(events)
    assert len(output)==expected
    results.append(dict(case=name,input=events,accepted_presentations=output,expected_count=expected,actual_count=len(output),pass_check=len(output)==expected))
# A deliberately broad alternative demonstrates loss of valid events; this is not a proposed repair.
broad_count=len({e['cue'] for e in cases[1][1]})
assert broad_count==1 and cases[1][2]==2
record=dict(executed_utc=datetime.now(timezone.utc).isoformat(),fixture='Original synthetic event ledger with a deliberately stipulated identity contract',cases=results,checks_passed=4,known_bad_comparator=dict(rule='merge by cue name only',case='two_legitimate_actions',actual_count=broad_count,required_count=2,loses_valid_action=True),runtime_tested=False,network_simulated=False,audio_played=False,claude_trials=0,limits=['This key is defined by the toy task, not recommended as a complete production implementation.','No clock, latency, ordering, cancellation, expiry, authority, privacy, connection state or resource cleanup is simulated.','The observer row is a permitted delivery in this fixture; it does not establish actual game information rights.','Counts establish the declared ledger behavior only, not audible or visual quality.'])
(R/'session005-event-results.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps(dict(checks_passed=4,known_bad_comparator_exposed=True,game_or_model_trials=0)))
