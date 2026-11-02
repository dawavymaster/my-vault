from pathlib import Path
R=Path(__file__).resolve().parent;p=R/'finalize.py';s=p.read_text(encoding='utf-8')
extra="""('S47','Wube Factorio Staff — Version 2.0.44 Release Notes','2025-04-07','https://forums.factorio.com/viewtopic.php?t=128050','Staff release post read, with focus on tall docked tooltip scrolling and UI changes. This corroborates historical feature availability, not the Reddit reporter\'s configuration, fix or current client behavior. Forum replies are not treated as technical authority.','primary-staff-release-record-text-read'),
('S48','Microsoft — Xbox Accessibility Guideline 101 Text Display','updated 2026-03-04','https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101','Relevant text-display guidance read, including measurement, important UI contexts, scaling, icons, font style and spacing. Example images not visually inspected. Guidance is not a compliance finding or authority to override owner-approved SMASH settings.','official-guidance-focused-text-read'),
"""
extra=extra.replace("reporter's","reporter’s")
s=s.replace(']\nblocked=[',extra+']\nblocked=[',1)
s=s.replace('Forty-six primary sources','Forty-eight primary sources').replace('Session 005 adds eight primary entries','Session 005 adds ten primary entries').replace('range(39,47)','range(39,49)').replace('Eight primary source entries and one explicitly unverified community report','Ten primary source entries and one explicitly unverified community report; a staff release record corroborates only the historical scrolling feature')
s=s.replace("e['community_evidence_status']='unverified clipping report and suggested fixes; no client, image, version or fix inspected'","e['community_evidence_status']='unverified clipping report; historical scrolling feature corroborated by staff release record, but no report-specific client, image, version or fix inspected'")
s=s.replace('Used only as a concrete investigation scenario.','Used only as a concrete investigation scenario; S47 corroborates a historical feature, not this report-specific fix.')
p.write_text(s,encoding='utf-8')
