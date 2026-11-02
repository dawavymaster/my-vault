"""Original offline lifecycle and interval witnesses; no Roblox/OS resources."""
from __future__ import annotations
import copy, hashlib, json, math
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Ticket:
    epoch:int
    serial:int

class CameraOwner:
    """Declared single-thread ownership stack; not an engine camera controller."""
    def __init__(self,baseline):
        self.epoch=0;self.serial=0;self.base=copy.deepcopy(baseline)
        self.layers=[];self.visible=copy.deepcopy(baseline)
    def _refresh(self):self.visible=copy.deepcopy(self.layers[-1][1] if self.layers else self.base)
    def begin(self,state):
        self.serial+=1;ticket=Ticket(self.epoch,self.serial)
        self.layers.append((ticket,copy.deepcopy(state)));self._refresh();return ticket
    def sample(self,ticket,state):
        if not self.layers or self.layers[-1][0]!=ticket:return False
        self.layers[-1]=(ticket,copy.deepcopy(state));self._refresh();return True
    def release(self,ticket):
        if ticket.epoch!=self.epoch:return False
        old=len(self.layers);self.layers=[row for row in self.layers if row[0]!=ticket]
        if len(self.layers)==old:return False
        self.visible=copy.deepcopy(self.base);return True
    def external_replace(self,baseline):
        self.epoch+=1;self.layers=[];self.base=copy.deepcopy(baseline);self._refresh()

class Pool:
    def __init__(self):self.serial=0;self.active={}
    def acquire(self,key):
        if key in self.active:raise ValueError('slot is already owned')
        self.serial+=1;self.active[key]=self.serial;return(key,self.serial)
    def release(self,ticket):
        key,serial=ticket
        if self.active.get(key)!=serial:return False
        del self.active[key];return True

class Scope:
    """Synchronous cleanup callbacks only; captures failures, never async completion."""
    def __init__(self):self.active=True;self.cleanups=[];self.errors=[]
    def _dispose(self,label,callback):
        try:callback()
        except Exception as error:self.errors.append({'label':label,'error_type':type(error).__name__,'message':str(error)})
    def adopt(self,label,callback):
        if not callable(callback):raise ValueError('cleanup must be callable')
        if not self.active:self._dispose(label,callback);return False
        self.cleanups.append((label,callback));return True
    def close(self):
        if not self.active:return False
        self.active=False
        pending=self.cleanups;self.cleanups=[]
        for label,callback in reversed(pending):self._dispose(label,callback)
        return True

class DeferredSignal:
    """Models only the documented pending-callback disconnect/destroy distinction."""
    def __init__(self):self.alive=True;self.serial=0;self.connections={};self.queue=[]
    def connect(self,callback):
        if not self.alive:raise ValueError('destroyed source')
        self.serial+=1;self.connections[self.serial]=callback;return self.serial
    def fire(self,payload):
        if self.alive:
            self.queue.extend((key,callback,payload) for key,callback in self.connections.items())
    def disconnect(self,key):
        self.connections.pop(key,None);self.queue=[item for item in self.queue if item[0]!=key]
    def destroy(self):self.alive=False;self.connections={}
    def drain(self):
        pending=self.queue;self.queue=[]
        for _,callback,payload in pending:callback(payload)

def finite(value):
    if type(value) not in (int,float) or not math.isfinite(value):raise ValueError('finite numeric time required')
    return float(value)

def union_length(intervals):
    """Elapsed union of intervals, not processor work."""
    ordered=sorted((finite(a),finite(b)) for a,b in intervals)
    if any(b<a for a,b in ordered):raise ValueError('reversed interval')
    if not ordered:return 0.0
    total=0.0;start,end=ordered[0]
    for a,b in ordered[1:]:
        if a<=end:end=max(end,b)
        else:total+=end-start;start,end=a,b
    return total+end-start

def span_report(spans):
    """Input is invented complete same-clock spans, not a MicroProfiler dump parser."""
    byid={}
    for s in spans:
        if not isinstance(s.get('id'),str) or not s['id'] or s['id'] in byid:raise ValueError('unique span id required')
        if not isinstance(s.get('thread'),str) or not s['thread']:raise ValueError('thread required')
        a,b=finite(s['start']),finite(s['end'])
        if b<a:raise ValueError('negative span duration')
        byid[s['id']]={**s,'start':a,'end':b}
    children={sid:[] for sid in byid}
    for sid,s in byid.items():
        parent=s.get('parent')
        if parent is not None:
            if parent not in byid:raise ValueError('missing parent')
            p=byid[parent]
            if p['thread']!=s['thread']:raise ValueError('parent is on another thread')
            if s['start']<p['start'] or s['end']>p['end']:raise ValueError('child outside parent')
            children[parent].append(s)
        seen=set();walk=sid
        while walk is not None:
            if walk in seen:raise ValueError('parent cycle')
            seen.add(walk);walk=byid[walk].get('parent')
            if walk is not None and walk not in byid:raise ValueError('missing ancestor')
    # Every overlap on a thread must be declared through ancestry. Equal or
    # contained intervals with missing parent links are ambiguous and rejected.
    def ancestors(sid):
        out=set();p=byid[sid].get('parent')
        while p is not None:out.add(p);p=byid[p].get('parent')
        return out
    ids=list(byid)
    for i,a_id in enumerate(ids):
        for b_id in ids[i+1:]:
            a,b=byid[a_id],byid[b_id]
            if a['thread']==b['thread'] and max(a['start'],b['start'])<min(a['end'],b['end']):
                if a_id not in ancestors(b_id) and b_id not in ancestors(a_id):raise ValueError('overlap without ancestry')
    exclusive={}
    for sid,s in byid.items():
        exclusive[sid]=(s['end']-s['start'])-union_length([(c['start'],c['end']) for c in children[sid]])
    roots=[s for s in byid.values() if s.get('parent') is None]
    threads=sorted(set(s['thread'] for s in roots))
    busy={t:union_length([(s['start'],s['end']) for s in roots if s['thread']==t]) for t in threads}
    return {'unit':'declared synthetic milliseconds','inclusive_sum_ms':sum(s['end']-s['start'] for s in byid.values()),'exclusive_ms':exclusive,'thread_busy_ms':busy,'aggregate_thread_busy_ms':sum(busy.values()),'wall_union_ms':union_length([(s['start'],s['end']) for s in roots]),'meaning':'A union is observed span coverage, not end-to-end frame duration or GPU/device performance.'}

def witness():
    camera=CameraOwner('gameplay');a=camera.begin('cinematic-A');b=camera.begin('cinematic-B')
    camera.release(a);under_b=camera.visible;camera.release(b);after_b=camera.visible
    stale=camera.begin('old-shot');camera.external_replace('new-character');stale_result=camera.release(stale)
    scope=Scope();actions=[]
    scope.adopt('first',lambda:actions.append(('first',scope.active)))
    def failing():actions.append(('failing',scope.active));raise RuntimeError('declared synthetic cleanup fault')
    scope.adopt('fails',failing);scope.adopt('last',lambda:actions.append(('last',scope.active)));scope.close()
    signal=DeferredSignal();delivered=[];signal.connect(lambda value:delivered.append(value));signal.fire('queued');signal.destroy();signal.drain()
    spans=[{'id':'frame-work','thread':'main','start':0,'end':10},{'id':'query','parent':'frame-work','thread':'main','start':2,'end':6},{'id':'sorting','parent':'query','thread':'main','start':3,'end':4},{'id':'worker','thread':'worker','start':1,'end':8}]
    return {'schema_version':1,'scope':'original offline lifecycle and synthetic interval models only','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'camera':{'after_older_release':under_b,'after_both_release':after_b,'after_external_replace':camera.visible,'stale_release_succeeded':stale_result},'cleanup':{'order_and_active_state':actions,'errors':scope.errors},'deferred_destroy':{'queued_callbacks_still_delivered':delivered},'spans':span_report(spans),'limits':['No Roblox instances, signals, scheduler, camera or profiling capture executed.','All source intervals and resource names are invented.','No network clock alignment, media playback, frame-time improvement or visual quality claim.']}

if __name__=='__main__':print(json.dumps(witness(),indent=2))

