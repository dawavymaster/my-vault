"""Original bounded synthetic models; no Roblox, network, renderer or device calls.

These models demonstrate counterexamples and accounting invariants, not production
implementations or claims about Roblox's collision solver or packet serialization.
"""
from __future__ import annotations
import hashlib
import json
import math
from dataclasses import dataclass
from pathlib import Path


def finite(value, label):
    if isinstance(value, bool) or not isinstance(value, (float, int)) or not math.isfinite(value):
        raise ValueError(label + ' must be a finite number')
    return float(value)


def integer(value, label):
    if type(value) is not int or not 0 <= value <= 2**53 - 1:
        raise ValueError(label + ' must be a nonnegative exact-range integer')
    return value


class CosmeticReceiver:
    """One externally authorized stream. Generation is never learned from a packet.

    now and sent must already be in the SAME declared trusted clock domain.
    No clock synchronization or stream registry is implemented here.
    """
    def __init__(self, generation, max_age=0.25, future_tolerance=0.02):
        self.generation = integer(generation, 'generation')
        self.max_age = finite(max_age, 'max_age')
        self.future_tolerance = finite(future_tolerance, 'future_tolerance')
        if self.max_age <= 0 or self.future_tolerance < 0:
            raise ValueError('invalid age policy')
        self.last_sequence = -1
        self.value = None
        self.closed = False

    def close(self):
        self.closed = True
        self.value = None

    def accept(self, generation, sequence, sent, now, value):
        generation = integer(generation, 'generation')
        sequence = integer(sequence, 'sequence')
        sent, now, value = finite(sent, 'sent'), finite(now, 'now'), finite(value, 'value')
        if self.closed: return 'closed'
        if generation != self.generation: return 'wrong-generation'
        if sequence <= self.last_sequence: return 'stale-sequence'
        age = now - sent
        if age > self.max_age: return 'expired'
        if age < -self.future_tolerance: return 'future'
        self.last_sequence, self.value = sequence, value
        return 'accepted'


class CostBucket:
    """Single server-owned budget; cost is abstract work units, NOT encoded bytes."""
    def __init__(self, capacity, refill_per_second, now=0):
        self.capacity = finite(capacity, 'capacity')
        self.refill = finite(refill_per_second, 'refill')
        self.last = finite(now, 'now')
        if self.capacity <= 0 or self.refill < 0: raise ValueError('invalid policy')
        self.tokens = self.capacity

    def admit(self, cost, now):
        cost, now = finite(cost, 'cost'), finite(now, 'now')
        if cost <= 0 or now < self.last: raise ValueError('invalid cost or regressed clock')
        next_tokens = min(self.capacity, self.tokens + (now - self.last) * self.refill)
        if cost > next_tokens:
            self.tokens, self.last = next_tokens, now
            return False
        self.tokens, self.last = next_tokens - cost, now
        return True


def vector(value):
    if not isinstance(value, (list, tuple)) or len(value) != 3:
        raise ValueError('expected a three component vector')
    out = tuple(finite(v, 'component') for v in value)
    if max(abs(v) for v in out) > 1e6: raise ValueError('outside synthetic coordinate domain')
    return out


def sub(a, b): return tuple(x-y for x, y in zip(a, b))
def dot(a, b): return sum(x*y for x, y in zip(a, b))


def sphere_sweep(start_a, end_a, radius_a, start_b, end_b, radius_b):
    """Analytic two-sphere contact in double precision, normalized t=[0,1].
    Initial contact/overlap is reported separately. No rotations, triangles,
    acceleration, broadphase, collision groups, latency, or solver are modeled.
    """
    sa, ea, sb, eb = map(vector, (start_a, end_a, start_b, end_b))
    ra, rb = finite(radius_a, 'radius_a'), finite(radius_b, 'radius_b')
    if min(ra, rb) < 0 or max(ra, rb) > 1e5: raise ValueError('invalid synthetic radius')
    relative_start = sub(sa, sb)
    relative_delta = sub(sub(ea, sa), sub(eb, sb))
    radius = ra + rb
    c = dot(relative_start, relative_start) - radius*radius
    if c <= 0: return {'kind': 'initial-overlap-or-touch', 't': 0.0}
    a = dot(relative_delta, relative_delta)
    if a == 0: return {'kind': 'miss', 't': None}
    b = 2*dot(relative_start, relative_delta)
    discriminant = b*b - 4*a*c
    if discriminant < 0: return {'kind': 'miss', 't': None}
    root = math.sqrt(discriminant)
    # Stable quadratic roots reduce cancellation for a far first contact.
    q = -0.5*(b + math.copysign(root, b))
    roots = [q/a, c/q] if q else [-b/(2*a)]
    valid = [t for t in roots if 0 <= t <= 1]
    return {'kind': 'swept-contact', 't': min(valid)} if valid else {'kind': 'miss', 't': None}


def impulse_change(mass, impulse, position, center):
    """Linear velocity and angular MOMENTUM change, never angular velocity."""
    mass = finite(mass, 'mass')
    if not 1e-9 <= mass <= 1e12: raise ValueError('mass outside bounded synthetic domain')
    j, p, c = map(vector, (impulse, position, center))
    r = sub(p, c)
    cross = (r[1]*j[2]-r[2]*j[1], r[2]*j[0]-r[0]*j[2], r[0]*j[1]-r[1]*j[0])
    return {'delta_velocity': tuple(v/mass for v in j), 'delta_angular_momentum': cross}


def candidate_selection(records, target_limit, early_part_cap=None):
    """Explicit ordered synthetic candidate records, NOT an engine query emulator.

    Records contain actor identity or None, eligibility, and actor distance.
    The early cap is a deliberate defective-policy control. A real WorldRoot
    ordering contract is neither asserted nor simulated.
    """
    integer(target_limit, 'target_limit')
    if target_limit < 1: raise ValueError('target limit must be positive')
    if not isinstance(records, list) or len(records) > 10000:
        raise ValueError('bounded candidate list required')
    prepared=[]
    actor_distances={}
    for record in records:
        if not isinstance(record,dict) or set(record)!={'actor','eligible','distance'}:
            raise ValueError('invalid candidate schema')
        actor=record['actor']; eligible=record['eligible']; distance=finite(record['distance'],'distance')
        if actor is not None and (not isinstance(actor,str) or not actor or len(actor)>64):
            raise ValueError('invalid actor identity')
        if type(eligible) is not bool or distance < 0:raise ValueError('invalid eligibility/distance')
        if actor is not None:
            if actor in actor_distances and actor_distances[actor]!=distance:
                raise ValueError('one actor must have one declared actor-distance metric')
            actor_distances[actor]=distance
        prepared.append(record)
    if early_part_cap is not None:
        integer(early_part_cap,'early_part_cap')
        if early_part_cap < 1:raise ValueError('early cap must be positive or None')
        prepared=prepared[:early_part_cap]
    actors={r['actor']:r['distance'] for r in prepared if r['eligible'] and r['actor'] is not None}
    return [actor for actor,_ in sorted(actors.items(),key=lambda item:(item[1],item[0]))[:target_limit]]


@dataclass
class StepLedger:
    """Bounded callbacks with retained time debt; does not implement engine stepping."""
    step: float
    max_steps: int
    debt: float = 0.0
    received: float = 0.0
    processed: float = 0.0
    discarded: float = 0.0

    def __post_init__(self):
        self.step = finite(self.step, 'step')
        integer(self.max_steps, 'max_steps')
        if not 1e-6 <= self.step <= 1 or not 1 <= self.max_steps <= 10000:
            raise ValueError('invalid bounded step policy')
        if any(v != 0 for v in (self.debt, self.received, self.processed, self.discarded)):
            raise ValueError('ledger must begin empty')

    def advance(self, elapsed):
        elapsed = finite(elapsed, 'elapsed')
        if not 0 <= elapsed <= 3600 or self.received + elapsed > 1e9:
            raise ValueError('elapsed outside bounded synthetic domain')
        self.received += elapsed
        self.debt += elapsed
        count = min(self.max_steps, int((self.debt + self.step*1e-12)/self.step))
        used = count*self.step
        self.debt = max(0.0, self.debt-used)
        self.processed += used
        return count

    def discard_debt(self):
        amount = self.debt
        self.discarded += amount
        self.debt = 0.0
        return amount

    def balance_error(self):
        return self.received - self.processed - self.debt - self.discarded


def witness():
    receiver = CosmeticReceiver(4)
    statuses = [receiver.accept(4, seq, sent, 1.0, value) for seq, sent, value in [(8,.9,80),(6,.91,60),(12,.5,120),(9,.95,90)]]
    budget = CostBucket(6, 2)
    admission = [budget.admit(cost, now) for cost, now in [(3,0),(3,0),(1,0),(2,.5),(2,1)]]
    crossing = sphere_sweep((-5,0,0),(5,0,0),.5,(0,0,0),(0,0,0),.5)
    moving = sphere_sweep((-5,0,0),(5,0,0),.5,(5,0,0),(-5,0,0),.5)
    inside = sphere_sweep((0,0,0),(3,0,0),.5,(0,0,0),(0,0,0),.5)
    ledger = StepLedger(.01, 4)
    steps = [ledger.advance(t) for t in [.025,.25,0,0,0,0,0,0]]
    discarded = ledger.discard_debt()
    candidates=[{'actor':None,'eligible':False,'distance':1} for _ in range(4)]+[{'actor':'legal-target','eligible':True,'distance':2}]
    return {'schema_version':1,'scope':'original offline synthetic algebra and protocol models; no engine/network/device benchmark',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'cosmetic_statuses':statuses,'final_cosmetic_value':receiver.value,'cost_admission':admission,
        'stationary_target_sweep':crossing,'moving_target_sweep':moving,'initial_overlap':inside,
        'negative_control_endpoint_only_detects_crossing':any(abs(x)<=1 for x in (-5,5)),
        'impulse':impulse_change(2,(0,10,0),(1,0,0),(0,0,0)),
        'candidate_cap_control':{'declared_candidate_count':len(candidates),'early_cap_four':candidate_selection(candidates,1,4),'filter_then_select':candidate_selection(candidates,1),'scope':'fixed explicit candidate order; not Roblox query behavior'},
        'step_ledger':{'callback_steps':steps,'received':ledger.received,'processed':ledger.processed,'discarded':discarded,'balance_error':ledger.balance_error()},
        'limits':['No Roblox API operation, packet serializer, clock sync, collision solver, live game, or GPU/device performance measurement.','Unit cases exercise bounded model assumptions, not production conformance.']}


if __name__ == '__main__': print(json.dumps(witness(), indent=2))
