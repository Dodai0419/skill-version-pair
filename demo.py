import json
from harness import ROOT,observe
rows=json.loads((ROOT/'tests/inputs.json').read_text())
result,status=observe(rows[0])
print(result['stdout'].rstrip())
raise SystemExit(status)
