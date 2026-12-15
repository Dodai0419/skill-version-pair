import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from harness import ROOT,observe
cases=json.loads((ROOT/'tests/inputs.json').read_text())
with (ROOT/'tests/upstream_cases.jsonl').open('w',encoding='utf8',newline='\n') as f:
    for case in cases:
        out,code=observe(case,True)
        if code not in (0,1) or (code and not out['stderr'].startswith(('plugin.json version','marketplace.json version'))): raise RuntimeError(str(out)[:800])
        f.write(json.dumps(dict(input=case,output=out,exit=code))+'\n')
