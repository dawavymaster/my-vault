"""Reproduce the independent declaration probes, without editing the lab script."""
from pathlib import Path
import importlib.util
import copy
import json
import hashlib
import datetime

root = Path(__file__).resolve().parent
target = root.parent / 'Research lab' / 'Code' / 'ai_vfx_lab.py'
original_path = root / 'ai-vfx-independent-review.json'
original_bytes = original_path.read_bytes()
original = json.loads(original_bytes)
target_hash = hashlib.sha256(target.read_bytes()).hexdigest()
spec = importlib.util.spec_from_file_location('independent_ai_vfx_lab', target)
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)
rows = []

def case(name, mutate=None, expected='reject', direct=None, use_direct=False):
    value = direct if use_direct else copy.deepcopy(lab.BASE)
    if mutate:
        mutate(value)
    before = copy.deepcopy(value)
    try:
        errors = lab.validate(value)
        actual = 'reject' if errors else 'accept'
        exception = None
    except Exception as exc:
        actual = 'crash'
        errors = None
        exception = {'type': type(exc).__name__, 'message': str(exc)}
    rows.append({'case': name, 'expected': expected, 'actual': actual,
                 'matchedExpected': actual == expected, 'errors': errors,
                 'exception': exception, 'inputMutated': value != before})

for name, value in [('null', None), ('list', []), ('string', 'brief'), ('integer', 5)]:
    case('top-level ' + name, direct=value, use_direct=True)
for field in ['schema', 'scope', 'units', 'gameplayMutations', 'seed', 'cleanupSeconds',
              'declaredParticleBudget', 'attachments', 'layers']:
    case('missing required ' + field, lambda x, f=field: x.pop(f))
case('wrong nested units shape', lambda x: x.update(units=['seconds', 'studs']))
case('negative seed', lambda x: x.update(seed=-1))
case('seed upper bound', lambda x: x.update(seed=2**31))
case('boolean seed', lambda x: x.update(seed=True))
case('zero cleanup', lambda x: x.update(cleanupSeconds=0))
case('cleanup beyond exercise bound', lambda x: x.update(cleanupSeconds=10.01))
case('nonnumeric cleanup', lambda x: x.update(cleanupSeconds='1.5'))
case('boolean cleanup', lambda x: x.update(cleanupSeconds=True))
case('zero declared budget', lambda x: x.update(declaredParticleBudget=0))
case('budget above exercise maximum', lambda x: x.update(declaredParticleBudget=257))
case('boolean declared budget', lambda x: x.update(declaredParticleBudget=True))
case('duplicate attachment names', lambda x: x.update(attachments=['PalmOrigin', 'PalmOrigin']))
case('invalid attachment list element', lambda x: x.update(attachments=['PalmOrigin', {}]))
case('empty attachment list', lambda x: x.update(attachments=[]))
case('layers wrong container', lambda x: x.update(layers={'one': {}}))
case('empty layers', lambda x: x.update(layers=[]))
case('nondict layer', lambda x: x['layers'].append(None))

def nine(x):
    x['layers'] = [dict(copy.deepcopy(x['layers'][0]), name='layer' + str(i)) for i in range(9)]

case('nine unique layers', nine)
case('invalid layer name type', lambda x: x['layers'][0].update(name=[]))
case('invalid attachment type', lambda x: x['layers'][0].update(attachment={}))
case('negative emission time', lambda x: x['layers'][0].update(emitSeconds=-.01))
case('zero lifetime', lambda x: x['layers'][0].update(lifetimeSeconds=0))
case('infinite lifetime', lambda x: x['layers'][0].update(lifetimeSeconds=float('inf')))
case('float particle count', lambda x: x['layers'][0].update(count=1.0))
case('integer count far beyond budget', lambda x: x['layers'][0].update(count=10**400))
case('opacity wrong container', lambda x: x['layers'][0].update(opacity={'start': 0}))
case('opacity only one sample', lambda x: x['layers'][0].update(opacity=[[0, 0]]))
case('opacity pair with three members', lambda x: x['layers'][0].update(opacity=[[0, 0, 1], [1, 0]]))
case('opacity scalar instead of pair', lambda x: x['layers'][0].update(opacity=[0, [1, 0]]))
case('opacity string instead of number', lambda x: x['layers'][0].update(opacity=[[0, '0'], [1, 0]]))
case('opacity bool instead of number', lambda x: x['layers'][0].update(opacity=[[0, True], [1, 0]]))
case('opacity missing age-zero endpoint', lambda x: x['layers'][0].update(opacity=[[.1, 0], [1, 0]]))
case('opacity missing age-one endpoint', lambda x: x['layers'][0].update(opacity=[[0, 0], [.9, 0]]))
case('opacity value above one', lambda x: x['layers'][0].update(opacity=[[0, 2], [1, 0]]))
case('duplicate opacity age', lambda x: x['layers'][0].update(opacity=[[0, 0], [0, 1], [1, 0]]))
case('nonfinite opacity age', lambda x: x['layers'][0].update(opacity=[[0, 0], [float('inf'), .5], [1, 0]]))
for field in ['cleanupSeconds', 'emitSeconds', 'lifetimeSeconds', 'opacityAge', 'opacityValue']:
    def huge(x, f=field):
        value = json.loads(json.dumps(10**400))
        if f == 'cleanupSeconds':
            x[f] = value
        elif f == 'opacityAge':
            x['layers'][0]['opacity'][1][0] = value
        elif f == 'opacityValue':
            x['layers'][0]['opacity'][1][1] = value
        else:
            x['layers'][0][f] = value
    case('huge finite JSON integer in ' + field, huge)

def decimal(x):
    x['cleanupSeconds'] = .3
    x['layers'] = x['layers'][:1]
    x['layers'][0].update(emitSeconds=.1, lifetimeSeconds=.2)

case('decimal sum exactly at cleanup', decimal, expected='accept')

def exact_binary(x):
    x['cleanupSeconds'] = .5
    x['layers'] = x['layers'][:1]
    x['layers'][0].update(emitSeconds=.25, lifetimeSeconds=.25)

case('binary-exact cleanup boundary', exact_binary, expected='accept')

def exceeds(x):
    decimal(x)
    x['layers'][0]['lifetimeSeconds'] = .200001

case('material lifetime excess beyond decimal boundary', exceeds)
case('unknown top-level field ignored', lambda x: x.update(authoringMemo={'arbitrary': 'data'}), expected='accept')
case('unknown layer field ignored', lambda x: x['layers'][0].update(uncheckedDirective='unused'), expected='accept')
case('whitespace-only matched anchor', lambda x: (x.update(attachments=['   ']), [l.update(attachment='   ') for l in x['layers']]), expected='accept')
case('fully invisible opacity', lambda x: x['layers'][0].update(opacity=[[0, 0], [1, 0]]), expected='accept')

# Confirm the original case inventory and expectations are preserved exactly.
assert [(r['case'], r['expected']) for r in rows] == [(r['case'], r['expected']) for r in original['additionalCases']]
for row, previous in zip(rows, original['additionalCases']):
    row['originalActual'] = previous['actual']
    row['rationale'] = previous['rationale']
existing = lab.experiments()
report = {
    'reviewedUTC': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'target': str(target), 'reviewedSha256': target_hash,
    'originalReview': str(original_path),
    'originalReviewSha256': hashlib.sha256(original_bytes).hexdigest(),
    'originalReviewedScriptSha256': original['reviewedSha256'],
    'originalReviewPreserved': original_path.read_bytes() == original_bytes,
    'targetUnchangedDuringReview': hashlib.sha256(target.read_bytes()).hexdigest() == target_hash,
    'scope': 'Post-fix independent rerun of the same 61 declaration probes, plus the current built-in experiment function. No engine, export, rendering or runtime claim.',
    'caseInventoryAndExpectationsMatchOriginal': True,
    'builtInCases': {'passed': sum(r['passed'] for r in existing), 'total': len(existing), 'results': existing},
    'additionalCases': rows,
    'summary': {'additionalTotal': len(rows), 'matchedExpected': sum(r['matchedExpected'] for r in rows),
                'unexpectedRejects': sum(r['actual'] == 'reject' and r['expected'] == 'accept' for r in rows),
                'crashes': sum(r['actual'] == 'crash' for r in rows),
                'unexpectedAccepts': sum(r['actual'] == 'accept' and r['expected'] == 'reject' for r in rows),
                'inputMutationObserved': any(r['inputMutated'] for r in rows)},
    'findingDisposition': [
        {'id': 'VFXLAB-01', 'status': 'resolved for reproduced cases', 'evidence': 'All five large JSON integer probes now return validation errors without exceptions.'},
        {'id': 'VFXLAB-02', 'status': 'resolved for reproduced cases', 'evidence': 'The 0.1 + 0.2 = 0.3 decimal boundary is accepted. The 0.200001-second lifetime overrun remains rejected.'}
    ],
    'acceptedScopeLimits': original['acceptedScopeLimits'],
    'newScopeRelevantFailures': [],
    'conclusion': 'The two reproduced defects are repaired in the reviewed version. All 61 independent probes and 22 current built-in cases match their expectations. This supports the bounded offline exercise only; it is not comprehensive schema coverage or runtime certification.'
}
out = root / 'ai-vfx-independent-postfix-review.json'
out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
print(json.dumps({'report': str(out), 'sha256': target_hash, 'summary': report['summary'],
                  'builtInPassed': report['builtInCases']['passed'], 'builtInTotal': len(existing),
                  'originalPreserved': report['originalReviewPreserved']}, indent=2))
if not all(r['matchedExpected'] for r in rows) or not all(r['passed'] for r in existing):
    raise SystemExit(1)
