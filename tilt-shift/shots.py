"""Prints check times: one or two moments per shot."""
import json,sys
J=json.load(open(sys.argv[1]+'/timeline.json'));print(*sorted(set(round(x,2) for l in J['lines'] for x in ([l['a']+.15,l['b']+.3] if len(sys.argv)<3 else [l['b']+.3]))))
