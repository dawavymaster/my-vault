"""Integrate negative-control audit without changing original model or test code."""
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
p=ROOT/'Tools'/'finalize_batch.py';t=p.read_text(encoding='utf-8')
if 'lifecycle_mutation_evidence' not in t:
    anchor="session008_audit={'schema_version':1"
    inserted="""mutations=json.loads((RECORDS/'session008-mutation-audit.json').read_text(encoding='utf-8'))
mutation_checks=[mutations['base_model_sha256']==sha(ROOT/'Tools'/'lifecycle_span_witness.py'),mutations['base_test_sha256']==sha(ROOT/'Tools'/'test_lifecycle_span_witness.py')]
for mutant in mutations['mutants']:
    for path_key,hash_key in [('model_path','model_sha256'),('test_path','test_sha256'),('log_path','log_sha256')]:
        mutation_checks.append(mutant[hash_key]==sha(ROOT/mutant[path_key]))
mutation_record={'scope':mutations['scope'],'checks':mutations['mutation_checks'],'detected':mutations['detected'],'provenance_hash_checks':len(mutation_checks),'provenance_hash_mismatches':sum(not v for v in mutation_checks),'receipt_sha256':sha(RECORDS/'session008-mutation-audit.json'),'success':mutations['success'] and mutations['detected']==5 and all(mutation_checks),'counting':mutations['counting']}
"""
    t=t.replace(anchor,inserted+anchor)
    t=t.replace("'lifecycle_span_tests':lifecycle_record,'success':not(errors or unreachable or duplicates) and lifecycle_record['success']","'lifecycle_span_tests':lifecycle_record,'lifecycle_mutation_evidence':mutation_record,'success':not(errors or unreachable or duplicates) and lifecycle_record['success'] and mutation_record['success']")
    t=t.replace("validation['lifecycle_span_tests']=lifecycle_record","validation['lifecycle_span_tests']=lifecycle_record\nvalidation['lifecycle_mutation_evidence']=mutation_record")
    p.write_text(t,encoding='utf-8')
p=ROOT/'EP64 Cleanup library contracts need source and test inspection.md';t=p.read_text(encoding='utf-8')
anchor='## Acceptance and Claude task prompt'
paragraph="""## Executed falsification of our own witness

To check that this lesson applies to the new research artifact, five intentionally altered copies of the original Python model were run against the same test-method identities. The variants restore an obsolete camera baseline, abort cleanup on its first error, discard late-adopted resources, misrepresent pending callbacks after destruction, or sum nested spans as elapsed time. All five were detected, with the full twenty-five-method suite reached in each run. These are five negative-control checks, not 125 additional unique tests.

The preserved variants are deliberately unsuitable implementation examples. They validate selected detector sensitivity, not the completeness of the unmodified model and not Trove's runtime behavior. The deferred-event variant specifically tests whether the model preserves its documented source contract.

"""
if paragraph not in t:p.write_text(t.replace(anchor,paragraph+anchor),encoding='utf-8')
p=ROOT/'Tools'/'Lifecycle and span witness guide.md';t=p.read_text(encoding='utf-8')
anchor='## Deliberate limits'
paragraph="""## Deliberately broken variants

Five controlled copies were altered to introduce a stale camera restore, interrupted cleanup, dropped late resources, incorrect pending-event semantics or double-counted timing. The existing suite detected all five after reaching its full twenty-five methods. This is a separate five-check falsification audit, not 125 new unique tests or a guarantee that every possible defect is detected.

The [mutation audit](../Records/session008-mutation-audit.json) identifies each exact altered model, unchanged test copy and failing output. Everything under Records/session008-mutations is an intentionally broken negative control and must not be reused as production code.

"""
if paragraph not in t:p.write_text(t.replace(anchor,paragraph+anchor),encoding='utf-8')
p=ROOT/'Records'/'session008-mutations'/'README.txt'
p.write_text('INTENTIONALLY BROKEN NEGATIVE CONTROLS\n\nThese model copies deliberately contain defects or source-contract mismatches. They exist only to verify that the original diagnostic tests detect selected failures. Do not import them as implementation examples. The supported original offline model is Tools/lifecycle_span_witness.py, which itself is not a Roblox implementation. See Records/session008-mutation-audit.json for source hashes, test outcomes and limits. The five runs reuse the same 25 method identities; they are not 125 additional tests.\n',encoding='utf-8')
print('Integrated five detected controlled variants and explicit non-production labels.')

