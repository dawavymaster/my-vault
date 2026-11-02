"""Original finite persistence fault models, with no service/account/network access.

These models explore selected interleavings and crash boundaries. They do not
emulate Roblox consistency, scheduling, cache internals, purchase processing or
MemoryStore behavior beyond the explicitly modeled contracts.
"""
from __future__ import annotations
import copy
import hashlib
import itertools
import json
import math
from dataclasses import dataclass
from pathlib import Path


def profile():
    return {'balance':0,'applied':{},'unknown_future_field':{'keep':True},'metadata':{'schema':2}}


def operation(identity, amount):
    if not isinstance(identity,str) or not 1<=len(identity)<=80:raise ValueError('invalid operation identity')
    if type(amount) is not int or not 1<=amount<=1000000:raise ValueError('invalid synthetic award')
    return {'id':identity,'amount':amount}


def award_transform(current, op):
    """Pure single-key value transformation; NOT a deployed receipt handler."""
    operation(op['id'],op['amount'])
    value=copy.deepcopy(current)
    prior=value['applied'].get(op['id'])
    if op['id'] in value['applied']:
        if type(prior) is not int or prior!=op['amount']:raise ValueError('same identity with a different or malformed payload')
        return value
    value['balance']+=op['amount']
    value['applied'][op['id']]=op['amount']
    return value


class Cell:
    def __init__(self,value=None):self.value=copy.deepcopy(profile() if value is None else value);self.revision=0
    def read(self):return self.revision,copy.deepcopy(self.value)
    def compare_and_set(self,revision,value):
        if revision!=self.revision:return False
        self.value=copy.deepcopy(value);self.revision+=1;return True


def schedules():
    """All 20 order-preserving interleavings of A/B read, transform, commit."""
    for positions in itertools.combinations(range(6),3):
        positions=set(positions);counts={'A':0,'B':0};events=[]
        for slot in range(6):
            actor='A' if slot in positions else 'B';phase=['read','transform','commit'][counts[actor]]
            counts[actor]+=1;events.append((actor,phase))
        yield events


def interleaving(events,ops):
    cell=Cell();workers={name:{'op':op,'calls':0} for name,op in ops.items()};unsafe_notices=[]
    def transform(name):
        worker=workers[name];worker['calls']+=1
        # Deliberately defective external side-effect control. Discarded callbacks
        # cannot undo a notification that already escaped this function.
        if worker['op']['id'] not in worker['snapshot']['applied']:unsafe_notices.append(name)
        worker['proposal']=award_transform(worker['snapshot'],worker['op'])
    for name,phase in events:
        worker=workers[name]
        if phase=='read':worker['revision'],worker['snapshot']=cell.read()
        elif phase=='transform':transform(name)
        elif phase=='commit':
            if not cell.compare_and_set(worker['revision'],worker['proposal']):
                worker['revision'],worker['snapshot']=cell.read();transform(name)
                if not cell.compare_and_set(worker['revision'],worker['proposal']):raise AssertionError('model has no third writer')
        else:raise ValueError('unknown phase')
    return {'value':cell.value,'callbacks':sum(w['calls'] for w in workers.values()),'unsafe_external_notices':len(unsafe_notices),'schedule':[name+':'+phase for name,phase in events]}


def atomic_attempt(cell,op,fault='none'):
    if fault not in ('none','before-commit','after-commit'):raise ValueError('unknown fault')
    revision,current=cell.read();next_value=award_transform(current,op)
    if fault=='before-commit':return {'response':'error','actual_commit':False}
    if not cell.compare_and_set(revision,next_value):raise AssertionError('serial helper unexpected conflict')
    return {'response':'error' if fault=='after-commit' else 'success','actual_commit':True}


def verify_operation(read_succeeded,value,fresh,op):
    """Read evidence classification; a failed read is never an absent profile."""
    if not read_succeeded:return 'unknown-read-failed'
    if not fresh:return 'unknown-cached-read'
    if value is None:return 'not-observed-in-fresh-read'
    applied=value.get('applied',{})
    if op['id'] not in applied:return 'not-observed-in-fresh-read'
    seen=applied[op['id']]
    return 'committed' if type(seen) is int and seen==op['amount'] else 'identity-conflict'


@dataclass
class TemporaryQueueItem:
    payload: dict
    expires_at: float
    lease_seconds: float
    visible_at: float=0.0
    token: int=0
    removed: bool=False

    def __post_init__(self):
        if not math.isfinite(self.expires_at) or not math.isfinite(self.lease_seconds) or self.lease_seconds<=0:raise ValueError('invalid model timing')
        self.payload=copy.deepcopy(self.payload)
    def claim(self,now):
        if not math.isfinite(now):raise ValueError('invalid time')
        if self.removed or now>=self.expires_at or now<self.visible_at:return None
        self.token+=1;self.visible_at=now+self.lease_seconds
        return self.token,copy.deepcopy(self.payload)
    def remove(self,token,now):
        if not math.isfinite(now):raise ValueError('invalid time')
        if self.removed or token!=self.token or now>=self.visible_at or now>=self.expires_at:return False
        self.removed=True;return True


def canonical(value):
    """Strict JSON identity for SMALL local fixtures, not Roblox wire encoding."""
    def validate(item,depth=0):
        if depth>16:raise ValueError('fixture too deep')
        if item is None or type(item) in (str,bool,int):return
        if type(item) is float:
            if not math.isfinite(item):raise ValueError('nonfinite fixture')
            return
        if isinstance(item,list):
            for child in item:validate(child,depth+1)
            return
        if isinstance(item,dict):
            if any(type(k) is not str for k in item):raise ValueError('fixture object keys must be strings')
            for child in item.values():validate(child,depth+1)
            return
        raise ValueError('unsupported fixture type')
    validate(value)
    return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)


def digest(value):return hashlib.sha256(canonical(value).encode('utf-8')).hexdigest()


def field_state(record,key):return [key in record,record.get(key)]


def recovery_plan(before,bad,current,fields,field_versions=None):
    """Conservative top-level three-way repair; conflicts prevent the whole plan.
    Required evidence: known good, known bad, current, and explicitly affected
    fields. field_versions is an externally supplied APPLICATION mutation-ledger
    proof: bad/current field revisions. Roblox does not supply this per-field
    contract. Missing or changed lineage blocks repair even if values match.
    This does not discover causality or authorize production restoration.
    """
    for item in (before,bad,current):
        if not isinstance(item,dict):raise ValueError('expected fixture object')
        canonical(item)
    if not isinstance(fields,list) or not fields or len(set(fields))!=len(fields) or any(not isinstance(k,str) for k in fields):raise ValueError('invalid field selection')
    changes={};conflicts=[]
    for key in fields:
        good_state,bad_state,current_state=(field_state(record,key) for record in (before,bad,current))
        if canonical(good_state)==canonical(bad_state) or canonical(current_state)==canonical(good_state):continue
        proof=(field_versions or {}).get(key)
        lineage_ok=isinstance(proof,(list,tuple)) and len(proof)==2 and all(type(v) is int and v>=0 for v in proof) and proof[0]==proof[1]
        if canonical(current_state)!=canonical(bad_state) or not lineage_ok:conflicts.append(key);continue
        changes[key]=copy.deepcopy(good_state)
    return {'expected_current_sha256':digest(current),'changes':changes,'conflicts':conflicts,'scope':'selected top-level local fixture fields'}


def apply_recovery(current,plan):
    """Apply an internally produced trusted plan to a copy, never to a service.
    This is not a parser/validator for arbitrary untrusted plan documents.
    """
    if plan['conflicts']:raise ValueError('unresolved repair conflicts')
    if digest(current)!=plan['expected_current_sha256']:raise ValueError('stale repair plan')
    result=copy.deepcopy(current)
    for key,(present,value) in plan['changes'].items():
        if present:result[key]=copy.deepcopy(value)
        else:result.pop(key,None)
    return result


def witness():
    all_schedules=list(schedules())
    duplicate=[interleaving(s,{'A':operation('match-1',10),'B':operation('match-1',10)}) for s in all_schedules]
    distinct=[interleaving(s,{'A':operation('match-1',10),'B':operation('match-2',20)}) for s in all_schedules]
    cell=Cell();old_cache=cell.read()[1];op=operation('purchase-example',25)
    uncertain=atomic_attempt(cell,op,'after-commit')
    cached=verify_operation(True,old_cache,False,op);fresh=verify_operation(True,cell.read()[1],True,op)
    atomic_attempt(cell,op)
    queue=TemporaryQueueItem(operation('queue-award',5),100,10);consumer=Cell()
    first=queue.claim(0);atomic_attempt(consumer,first[1]);second=queue.claim(11)
    late_remove=queue.remove(first[0],11);atomic_attempt(consumer,second[1]);queue.remove(second[0],12)
    before={'coins':50,'wins':3,'settings':{'volume':.5}};bad={'coins':0,'wins':3,'settings':{'volume':.5}};current={'coins':0,'wins':4,'settings':{'volume':.7},'new_unlock':'hero-a'}
    plan=recovery_plan(before,bad,current,['coins'],{'coins':(1,1)});recovered=apply_recovery(current,plan)
    return {'schema_version':1,'scope':'original offline bounded fault/interleaving models; no Roblox service calls','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'interleavings':{'schedule_count':len(all_schedules),'distinct_scenarios':2,'duplicate_operation_balances':sorted(set(r['value']['balance'] for r in duplicate)),'distinct_operation_balances':sorted(set(r['value']['balance'] for r in distinct)),'callback_count_range':[min(r['callbacks'] for r in distinct),max(r['callbacks'] for r in distinct)],'max_unsafe_notice_count_for_one_award':max(r['unsafe_external_notices'] for r in duplicate),'one_counterexample':next(r for r in duplicate if r['unsafe_external_notices']>1)},'ambiguous_write':{'actual_outcome':uncertain,'cached_classification':cached,'fresh_classification':fresh,'balance_after_retry':cell.value['balance']},'queue_redelivery':{'first_token':first[0],'second_token':second[0],'expired_token_remove_succeeded':late_remove,'final_balance':consumer.value['balance'],'removed':queue.removed},'selective_recovery':{'before':before,'bad':bad,'current':current,'plan':plan,'recovered':recovered},'limits':['Finite two-writer compare-and-set model, not Roblox backend execution.','No real receipt, queue, caching, cross-key transaction, shutdown, network or performance test.','Queue timing and recovery fields are declared synthetic contracts.']}


if __name__=='__main__':print(json.dumps(witness(),indent=2))
