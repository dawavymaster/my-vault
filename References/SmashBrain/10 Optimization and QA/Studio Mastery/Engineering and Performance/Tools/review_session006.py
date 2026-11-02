"""Apply narrow evidence-review corrections, then capture the amended model."""
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
for file in ['Tools/capture_delivery_evidence.py','Tools/finalize_batch.py']:
    path=ROOT/file;text=path.read_text(encoding='utf-8')
    text=text.replace('int(count[1])==25','int(count[1])==28').replace("delivery['test_count']==25","delivery['test_count']==28")
    text=text.replace("'ideal_contact':8,'impulse_relationships'","'ideal_contact':8,'candidate_completeness':3,'impulse_relationships'")
    text=text.replace("'naive elapsed clamp erases debt'","'naive elapsed clamp erases debt','early candidate cap excludes the legal actor'")
    text=text.replace('five original bounded Python models','six original bounded Python models')
    text=text.replace('Twenty-five test methods','Twenty-eight test methods').replace('twenty-five executed offline model cases','twenty-eight executed offline model cases')
    path.write_text(text,encoding='utf-8')
for file in ['Tools/write_session006.py','Tools/Delivery and contact witness guide.md']:
    path=ROOT/file;text=path.read_text(encoding='utf-8')
    text=text.replace('five deliberately bounded models','six deliberately bounded models')
    text=text.replace('ideal translating-sphere contact, impulse vector relationships','ideal translating-sphere contact, candidate-selection completeness, impulse vector relationships')
    text=text.replace('Twenty-five distinct test cases','Twenty-eight distinct test cases')
    text=text.replace('Three impulse cases exercise','Three candidate cases test a decoration-density early-cap negative control, actor deduplication/selection and invalid or inconsistent distance data. Three impulse cases exercise')
    text=text.replace('It does not call Roblox, create sockets','The candidate model uses an explicit synthetic input order and asserts nothing about WorldRoot result ordering. It does not call Roblox, create sockets')
    path.write_text(text,encoding='utf-8')
path=next(ROOT.glob('EP44 *.md'));text=path.read_text(encoding='utf-8')
text=text.replace('These are useful counterexamples because','A further test evaluates 500 fixed-seed cases against an independent closest-approach distance oracle and checks the returned surface contact. This is one test method, not 500 separately counted tests; it does not cover every numerical extreme. These are useful counterexamples because')
path.write_text(text,encoding='utf-8')
path=next(ROOT.glob('EP45 *.md'));text=path.read_text(encoding='utf-8')
text=text.replace('This session did not execute that scene in Studio.','An executed offline selector demonstrates the cap failure with a declared input order: four ineligible decorative records followed by one legal target. A cap of four before filtering loses the target; filtering the complete set and selecting by the declared actor metric preserves it. Additional tests cover repeated body parts, deterministic distance ties and inconsistent per-actor distances. This is a consumer-policy counterexample, not an emulation or observation of engine query ordering.\n\nThis session did not execute that scene in Studio.')
path.write_text(text,encoding='utf-8')
print('Evidence-review changes applied; rerun the changed diagnostic before final audit.')
