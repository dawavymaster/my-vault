"""Add pinned read-only tool inspection, without running the upstream CLI."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent.parent
R=ROOT/'Records'
section='''## Inspected batch-tool boundary

The official batch processor at commit `135f57923b9e82c1841d35ca24582121c3aa4ca5` makes this recovery problem concrete. Its resume documentation says callback contents are reloaded, previous output is reset, and changed configurations apply to new tasks while existing tasks retain their earlier configuration. Source inspection confirms that Resume.Execute removes and recreates output files; FileIO identifies the specific logs and task records involved. This is a reason to archive evidence before a future authorized resume, not a claim that this session operated the tool. [Resume documentation](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/README.md), [Resume source](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/src/commands/resume.luau), [File I/O](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/src/util/fileio.luau).

The validation function creates a cloud Session Task that invokes the callback builder; it is not merely an offline parser. The stage-two utility caches callback text within its process before constructing worker scripts. Therefore review setup code as well as the returned per-item function, and do not treat validation as proof of harmless behavior or edit the file expecting existing workers to change. These conclusions come from reading source, without executing validation or creating a cloud task. [Validator](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/src/config/validators.luau), [Worker construction](https://github.com/Roblox/data-stores-batch-processor-cli/blob/135f57923b9e82c1841d35ca24582121c3aa4ca5/src/util/stage2-util.luau).

For a production plan, pin the executable revision and callback hash separately, retain a before-resume evidence directory, and decide whether mixed worker generations are compatible. Use a new transformation identity when semantics change; keep the old identity for a retry of the same operation. A valid recovery report must explain which revision handled each cohort. This is an original operational requirement, not a guarantee provided by the inspected tool.

'''
target=next(ROOT.glob('EP55 *.md'))
text=target.read_text(encoding='utf-8')
anchor='## Canary, stop conditions and audit'
if section not in text:target.write_text(text.replace(anchor,section+anchor),encoding='utf-8')
writer=ROOT/'Tools'/'write_session007.py'
text=writer.read_text(encoding='utf-8')
if section not in text:writer.write_text(text.replace(anchor,section+anchor),encoding='utf-8')
