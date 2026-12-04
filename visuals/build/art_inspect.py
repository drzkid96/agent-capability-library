"""Inspect the existing source-derived SVG transforms before writing motion rigs."""
import re
from render import ART

for name in ('CPLAN', 'RROT', 'RTAX', 'RCURVE', 'BQSEL'):
    print('\n===',name,'===')
    for idx, segment in enumerate(ART[name]):
        print('PART',idx,'LENGTH',len(segment))
        print('ROTATES',re.findall(r'rotate\([^)]+\)', segment, flags=re.I))
        print('TRANSFORMS',re.findall(r'transform="[^"]+"',segment)[:12])
        if name in ('RROT','RTAX'):
            print('SEGMENT',repr(segment[:2600]))
