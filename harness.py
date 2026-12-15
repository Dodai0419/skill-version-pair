"""Run one snapshot in an isolated project. Only line endings are normalized."""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONFIG = json.loads((ROOT / 'fixture-config.json').read_text(encoding='utf8'))
NAME = CONFIG['name']
def observe(case, reference=False):
    with tempfile.TemporaryDirectory() as tmp:
        cwd = Path(tmp)
        script = ROOT / ('reference/' + CONFIG['sourcefile'] if reference else CONFIG['tool'])
        args = []
        before = {}
        if NAME == 'api-row-proof':
            (cwd/'row.json').write_text(json.dumps(case),encoding='utf8')
            if reference:
                args = [sys.executable,'-c',"import json,runpy,sys; print(json.dumps(runpy.run_path(sys.argv[1])['check_entry'](0,json.load(open('row.json')))))",str(script)]
            else:
                args = [sys.executable,str(script),'row.json']
        elif NAME == 'inline-token-sheet':
            (cwd/'assets').mkdir()
            (cwd/'assets/design-tokens.css').write_text(case['css'],encoding='utf8')
            cwd = cwd/'nested'
            cwd.mkdir()
            args = ['node',str(script),*case['flags']]
        else:
            (cwd/'.claude-plugin').mkdir()
            (cwd/'package.json').write_text(json.dumps({'version':case['target']}),encoding='utf8')
            for f, data in [('plugin.json',{'name':'fixture','version':case['plugin']}),('marketplace.json',{'plugins':[{'name':'fixture','version':case['market']}]})]:
                (cwd/'.claude-plugin'/f).write_text(json.dumps(data, indent=case['indent'])+'\n',encoding='utf8')
            if reference:
                (cwd/'scripts').mkdir()
                script = Path(shutil.copyfile(script,cwd/'scripts/sync-plugin-version.mjs'))
            args = ['node',str(script),*case['flags']]
        proc = subprocess.run(args,cwd=cwd,capture_output=True,encoding='utf8',env={**os.environ,'PYTHONIOENCODING':'utf-8'},timeout=20)
        if NAME == 'skill-version-pair':
            before = {p.name:p.read_text(encoding='utf8') for p in sorted((cwd/'.claude-plugin').iterdir())}
        return {'stdout':proc.stdout,'stderr':proc.stderr,'files':before},proc.returncode

