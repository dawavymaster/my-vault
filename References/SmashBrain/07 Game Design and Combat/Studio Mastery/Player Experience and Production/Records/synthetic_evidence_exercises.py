"""Original teaching calculations. No player data, APIs, game builds or model runs."""
from pathlib import Path
from datetime import datetime, timezone, date
from fractions import Fraction
import json

D=Path(__file__).resolve().parent.parent

def cohort(name, novice, experienced):
    novice_rate=Fraction(1,5)
    experienced_rate=Fraction(4,5)
    returns=novice*novice_rate+experienced*experienced_rate
    return dict(name=name,novice_entrants=novice,experienced_entrants=experienced,
                novice_return_rate=float(novice_rate),experienced_return_rate=float(experienced_rate),
                return_count=int(returns),total_entrants=novice+experienced,
                aggregate_rate=float(returns/(novice+experienced)))

a=cohort('Synthetic A',80,20)
b=cohort('Synthetic B',20,80)
assert a['aggregate_rate']==0.32 and b['aggregate_rate']==0.68
assert a['novice_return_rate']==b['novice_return_rate']
assert a['experienced_return_rate']==b['experienced_return_rate']

window_days=7
entry=date(2026,10,22)
observed=date(2026,10,25)
age=(observed-entry).days
window=dict(kind='toy calendar-day outcome, not a platform query',entry_date=str(entry),
            observation_date=str(observed),age_days=age,required_window_days=window_days,
            complete=age>=window_days,outcome=None)
assert window['complete'] is False and window['outcome'] is None

before=dict(active_play_minutes=8,waiting_minutes=1)
after=dict(active_play_minutes=8,waiting_minutes=4)
for row in (before,after):
    row['total_session_minutes']=sum(row.values())
assert after['total_session_minutes']>before['total_session_minutes']
assert after['active_play_minutes']==before['active_play_minutes']

result=dict(updated_utc=datetime.now(timezone.utc).isoformat(),
    evidence_kind='executed local deterministic arithmetic on explicitly invented teaching fixtures',
    actual_player_data_used=False,platform_apis_called=False,game_implementation_tested=False,
    claude_evaluation_run=False,
    cases={
      'audience_composition':dict(cohorts=[a,b],interpretation='Aggregate return changes while both within-group rates remain fixed. No design improvement is established.'),
      'incomplete_observation':window,
      'session_duration':dict(before=before,after=after,interpretation='Longer total time is produced entirely by additional waiting. No increased enjoyment or active play is established.')
    },
    checks=['exact rational mixture arithmetic','unknown remains null for incomplete toy window','session total separated from active play'],
    all_checks_passed=True)
(D/'Records/session003-synthetic-calculations.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
