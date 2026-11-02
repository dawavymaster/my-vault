"""Offline audit of an explicitly declared, single-authority event ledger.

This is an original synthetic research utility, not a Roblox runtime adapter.
Consistent input does not prove authentic capture, gameplay quality or security.
No network access, installation, game connection or input mutation occurs.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

MAX_EVENTS = 50_000
MAX_BYTES = 10_000_000
KINDS = {'spawn', 'retire', 'decision', 'damage', 'control_begin', 'control_end', 'cleanup'}

class TraceError(ValueError):
    pass

def text(value, field):
    if not isinstance(value, str) or not value.strip() or len(value) > 256:
        raise TraceError(f'{field}: expected nonempty text of at most 256 characters')
    return value

def integer(value, field, minimum=0):
    if type(value) is not int or not minimum <= value <= 2**53-1:
        raise TraceError(f'{field}: expected integer from {minimum} through 2**53-1')
    return value

def number(value, field, minimum=0):
    try:
        valid = type(value) in (int, float) and math.isfinite(value) and minimum <= value <= 1e15
    except (OverflowError, TypeError):
        valid = False
    if not valid:
        raise TraceError(f'{field}: expected finite number from {minimum} through 1e15')
    return value

def mapping(value, field):
    if not isinstance(value, dict):
        raise TraceError(f'{field}: expected object')
    return value

def required(data, key, field):
    if key not in data:
        raise TraceError(f'{field}: missing {key}')
    return data[key]

def no_duplicate_keys(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise TraceError(f'duplicate JSON field: {k[:128]}')
        result[k] = v
    return result

def audit(data):
    data = mapping(data, 'trace')
    if required(data, 'schema_version', 'trace') != 1 or type(data['schema_version']) is not int:
        raise TraceError('schema_version: expected integer 1')
    run_id = text(required(data, 'run_id', 'trace'), 'run_id')
    origin = required(data, 'origin', 'trace')
    if origin not in ('synthetic', 'captured-unverified'):
        raise TraceError('origin: expected synthetic or captured-unverified')
    candidate = required(data, 'candidate_sha256', 'trace')
    if not isinstance(candidate, str) or not re.fullmatch(r'[a-f0-9]{64}', candidate):
        raise TraceError('candidate_sha256: expected lowercase 64-digit hash; authenticity remains unverified')
    clock = mapping(required(data, 'clock', 'trace'), 'clock')
    clock_id = text(required(clock, 'id', 'clock'), 'clock.id')
    if clock.get('unit') != 'seconds' or clock.get('domain') != 'single-server-authority':
        raise TraceError('clock: must declare seconds and single-server-authority; mixed-clock subtraction is unsupported')
    coverage = mapping(required(data, 'coverage', 'trace'), 'coverage')
    if coverage.get('state') not in ('complete', 'partial'):
        raise TraceError('coverage.state: expected complete or partial')
    if type(coverage.get('closed_activations')) is not bool:
        raise TraceError('coverage.closed_activations: expected boolean')
    expected = integer(required(coverage, 'expected_events', 'coverage'), 'coverage.expected_events', 1)
    if expected > MAX_EVENTS:
        raise TraceError('coverage.expected_events: exceeds bounded audit limit')
    policies = mapping(required(data, 'policies', 'trace'), 'policies')
    if not policies:
        raise TraceError('policies: at least one explicit policy is required')
    for name, policy in policies.items():
        text(name, 'policy name'); mapping(policy, 'policy')
        number(required(policy, 'max_control_s', name), name+'.max_control_s')
        number(required(policy, 'max_total_control_s', name), name+'.max_total_control_s')
        text(required(policy, 'source', name), name+'.source')
    events = required(data, 'events', 'trace')
    if not isinstance(events, list) or not events or len(events) > MAX_EVENTS:
        raise TraceError('events: expected nonempty bounded list')
    normalized=[]
    for i, e in enumerate(events):
        field=f'events[{i}]'; mapping(e, field)
        seq=integer(required(e,'seq',field), field+'.seq',1)
        at=number(required(e,'t',field),field+'.t')
        text(required(e,'actor',field),field+'.actor')
        integer(required(e,'generation',field),field+'.generation',1)
        if e.get('clock_id') != clock_id:
            raise TraceError(field+': clock_id differs; cannot compare these timestamps')
        if text(required(e,'kind',field),field+'.kind') not in KINDS:
            raise TraceError(field+': unknown event kind')
        if e['kind'] not in ('spawn','retire'):
            text(required(e,'activation',field),field+'.activation')
        if e['kind']=='decision':
            if type(e.get('accepted')) is not bool:
                raise TraceError(field+'.accepted: expected boolean')
            if text(required(e,'ability',field),field+'.ability') not in policies:
                raise TraceError(field+'.ability: unknown declared policy')
        if e['kind']=='damage':
            text(required(e,'damage_id',field),field+'.damage_id')
            text(required(e,'target',field),field+'.target')
            if number(required(e,'amount',field),field+'.amount') <= 0:
                raise TraceError(field+'.amount: expected positive damage')
        normalized.append(e)
    normalized.sort(key=lambda e:e['seq'])
    sequences=[e['seq'] for e in normalized]
    if len(set(sequences)) != len(sequences):
        raise TraceError('sequence: duplicate authority sequence number')
    if sequences[-1] > expected:
        raise TraceError('sequence: event exceeds declared expected_events')
    complete=coverage['state']=='complete'
    if complete and sequences != list(range(1, expected+1)):
        raise TraceError('sequence: complete capture has missing events')
    if any(b['t'] < a['t'] for a,b in zip(normalized,normalized[1:])):
        raise TraceError('clock: authority timestamps regress in sequence order')
    violations=[]; active={}; highest={}; activations={}; damage_seen=set()
    def fail(e,code,message):
        violations.append({'seq':e['seq'],'code':code,'message':message})
    for e in normalized:
        actor=e['actor']; gen=e['generation']; kind=e['kind']
        if kind=='spawn':
            if actor in active:
                fail(e,'spawn_without_retire','previous generation remains active')
            if gen <= highest.get(actor,0):
                fail(e,'generation_reuse','new generation must be greater than all earlier generations')
            active[actor]=gen;highest[actor]=max(highest.get(actor,0),gen)
            continue
        if kind=='retire':
            if active.get(actor)!=gen:
                fail(e,'retire_wrong_generation','retirement does not name the active generation')
            else:del active[actor]
            continue
        key=(actor,gen,e['activation'])
        # Old-generation cleanup can be legitimate; it must target its own key.
        if kind not in ('cleanup','control_end') and active.get(actor)!=gen:
            fail(e,'stale_generation','event attempts work for an inactive actor generation')
        if kind=='decision':
            if key in activations:
                fail(e,'duplicate_decision','activation has more than one decision')
            else:
                activations[key]={'accepted':e['accepted'],'ability':e['ability'],'cleaned':False,'hold_start':None,'total_hold':0.0,'decision_seq':e['seq']}
            continue
        state=activations.get(key)
        if state is None:
            fail(e,'unknown_activation','no preceding decision in this authority ledger');continue
        if state['cleaned']:
            fail(e,'after_cleanup','terminal cleanup already completed');continue
        if kind=='cleanup':
            if state['hold_start'] is not None:
                fail(e,'cleanup_with_control','control_end must be explicit before terminal cleanup')
            state['cleaned']=True;continue
        if not state['accepted']:
            fail(e,'rejected_activation_work','rejected activation cannot damage or control');continue
        if kind=='damage':
            damage_key=key+(e['damage_id'],)
            if damage_key in damage_seen:
                fail(e,'duplicate_damage','damage identity was already applied for this activation')
            damage_seen.add(damage_key)
        elif kind=='control_begin':
            if state['hold_start'] is not None:
                fail(e,'overlapping_control','control begins before the previous window ends')
            else:state['hold_start']=e['t']
        elif kind=='control_end':
            if state['hold_start'] is None:
                fail(e,'unmatched_control_end','control_end has no corresponding start')
            else:
                elapsed=e['t']-state['hold_start'];state['hold_start']=None
                state['total_hold']+=elapsed;policy=policies[state['ability']]
                if elapsed-policy['max_control_s'] > 1e-9:
                    fail(e,'control_window_limit','window exceeds this declared policy; verify the policy independently')
                if state['total_hold']-policy['max_total_control_s'] > 1e-9:
                    fail(e,'control_total_limit','sum of windows exceeds declared total policy')
    if complete and coverage['closed_activations']:
        for key,state in activations.items():
            if state['accepted'] and not state['cleaned']:
                violations.append({'seq':state['decision_seq'],'code':'missing_cleanup','message':'accepted activation has no terminal cleanup: '+repr(key)})
    sufficient=complete and coverage['closed_activations']
    status='violations_found' if violations else ('consistent_with_declared_contract' if sufficient else 'insufficient_coverage')
    return {'schema_version':1,'run_id':run_id,'status':status,'origin':origin,'events_reviewed':len(events),'candidate_sha256_provided':candidate,'violations':violations,'coverage_sufficient_for_declared_checks':sufficient,'limits':['Input authenticity and supplied candidate hash are not verified.','Declared policy is not independently approved or derived from live scripts.','Single authority ledger only: no client latency subtraction, physics, networking or animation simulation.','No proof of visual quality, game security, cross-attacker fairness or absence of unlogged work.']}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('trace',type=Path)
    args=p.parse_args(argv)
    try:
        with args.trace.open('rb') as stream:
            raw=stream.read(MAX_BYTES+1)
        if len(raw)>MAX_BYTES:raise TraceError('input exceeds size limit')
        data=json.loads(raw.decode('utf-8-sig'),object_pairs_hook=no_duplicate_keys)
        report=audit(data);report['input_sha256']=hashlib.sha256(raw).hexdigest()
        print(json.dumps(report,indent=2,allow_nan=False))
        return {'consistent_with_declared_contract':0,'violations_found':1,'insufficient_coverage':2}[report['status']]
    except (TraceError,ValueError,OSError,UnicodeError,RecursionError) as ex:
        print(json.dumps({'status':'invalid_input','error':str(ex)},indent=2));return 2

if __name__=='__main__':sys.exit(main())
