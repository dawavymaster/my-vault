"""Offline event/ownership model. This is NOT a Roblox renderer or performance test."""
from pathlib import Path
import math, json, csv, random

ROOT = Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/03 VFX/Non-mesh Production')
OUT = ROOT / 'Lab'
OUT.mkdir(parents=True, exist_ok=True)

def regular(fps):
    return [i / fps for i in range(1, fps + 1)]

def irregular():
    rng = random.Random(214)
    t, times = 0., []
    while t < 1:
        t = min(1., t + rng.uniform(1 / 100, 1 / 36))
        times.append(t)
    return times

def receive_births(times, rate=60, cancel_at=None):
    next_birth, ledger, batches = 1, [], []
    for received in times:
        n = 0
        while next_birth / rate <= received + 1e-10:
            due = next_birth / rate
            next_birth += 1
            if cancel_at is not None and due >= cancel_at:
                continue
            # Historical logical timestamp does not imply native Emit supports retroactive age.
            ledger.append({'due': due, 'received': received, 'delay': received - due})
            n += 1
        batches.append(n)
    return ledger, batches

schedules = {'30fps': regular(30), '60fps': regular(60), '144fps': regular(144),
             'jittered_seed214': irregular(),
             '60fps_with_250ms_gap': [t for t in regular(60) if not .4 < t < .65]}
rows, ledgers = [], {}
for name, times in schedules.items():
    births, batches = receive_births(times)
    cancelled, _ = receive_births(times, cancel_at=.63)
    rows.append({'schedule': name, 'updates': len(times), 'one_per_update_births': len(times),
                 'scheduled_logical_births': len(births), 'max_received_batch': max(batches),
                 'max_receive_delay_ms': round(max(b['delay'] for b in births) * 1000, 3),
                 'cancel_at_630ms_births': len(cancelled)})
    ledgers[name] = births

# Old callbacks on a recycled object: object identity alone remains true for both casts.
callbacks = [dict(owner='A', generation=1, when=.7), dict(owner='B', generation=2, when=.8)]
pool_current = dict(owner='B', generation=2)
naive_accepted = list(callbacks)
guarded_accepted = [c for c in callbacks if (c['owner'], c['generation']) ==
                    (pool_current['owner'], pool_current['generation'])]

# Event-id deduplication is additional to generation checks.
deliveries = [('B', 2, 'release'), ('B', 2, 'release'), ('A', 1, 'release')]
seen, accepted = set(), []
for owner, generation, event_id in deliveries:
    key = (owner, generation, event_id)
    if owner != 'B' or generation != 2 or key in seen:
        continue
    seen.add(key)
    accepted.append(key)

# Geometric history proxy, not the actual Trail tessellator.
positions = [0., 1., 2., 52., 53.]
segments = [abs(b - a) for a, b in zip(positions, positions[1:])]
uncleared = sum(segments)
reset_on_discontinuity = sum(s for s in segments if s <= 5)

checks = {
    'regular_update_counts_match_independent_fps': [rows[i]['updates'] for i in range(3)] == [30, 60, 144],
    'all_schedules_receive_60_logical_births': all(r['scheduled_logical_births'] == 60 for r in rows),
    'cancel_boundary_has_37_births_before_630ms': all(r['cancel_at_630ms_births'] == 37 for r in rows),
    'hitch_control_exposes_delayed_batch_of_15': rows[-1]['max_received_batch'] == 15,
    'hitch_is_not_claimed_frame_invariant': rows[-1]['max_receive_delay_ms'] > 200,
    'stale_callback_control_fails_without_token': len(naive_accepted) == 2 and len(guarded_accepted) == 1,
    'duplicate_event_and_old_owner_rejected': accepted == [('B', 2, 'release')],
    'trail_control_measures_50_unit_bridge': uncleared == 53 and reset_on_discontinuity == 3,
}
result = {'scope': 'Offline Python logical scheduling, generation ownership and geometric-history experiment',
          'not_tested': ['Roblox API calls', 'native emission interpolation', 'runtime frame cost', 'visual quality',
                         'network transport', 'live animation or game integration'],
          'schedules': rows, 'pool': {'naiveAccepted': naive_accepted, 'guardedAccepted': guarded_accepted},
          'deduplicated': accepted,
          'trailDistanceProxy': {'uncleared': uncleared, 'reset': reset_on_discontinuity, 'threshold': 5},
          'checks': checks, 'allChecksPass': all(checks.values()),
          'caveats': ['The 5-unit reset threshold is an arbitrary experimental input, not a game constant.',
                      'Cancellation uses logical due time; a production system may discard all late callbacks after cancellation.',
                      'Catch-up Emit calls can cluster births. Matching logical counts does not prove matching native appearance.',
                      'Stable pseudorandom inputs cannot guarantee deterministic cross-device rendering.']}
(OUT / 'results.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
(OUT / 'logical-birth-ledgers.json').write_text(json.dumps(ledgers, indent=2), encoding='utf-8')
with (OUT / 'schedules.csv').open('w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)
(OUT / 'lifecycle_lab.py').write_text(Path(__file__).read_text(encoding='utf-8'), encoding='utf-8')
print(json.dumps(result, indent=2))
assert all(checks.values()), 'An independently specified experiment invariant failed'
