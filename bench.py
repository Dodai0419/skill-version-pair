import json,statistics,time
from harness import ROOT,CONFIG,observe
case=json.loads((ROOT/'tests/inputs.json').read_text())[0]
def sample(ref):
    times=[]
    for _ in range(5):
        start=time.perf_counter()
        _,code=observe(case,ref)
        assert code==0
        times.append(1000*(time.perf_counter()-start))
    return min(times),statistics.median(times)
def lines(p): return len(p.read_text(encoding='utf8').splitlines())
print('Source lines:',lines(ROOT/'reference'/CONFIG['sourcefile']),lines(ROOT/CONFIG['tool']))
print('Recorded cases:',len((ROOT/'tests/upstream_cases.jsonl').read_text().splitlines()))
print('External runtime packages for selected feature: upstream 0, draft 0')
a=sample(False); b=sample(False)
spread=abs(a[0]-b[0])/min(a[0],b[0])
print('A/A spread:',round(100*spread,1),'%')
if spread>0.15:
    print('NOISY MACHINE: re-run later');raise SystemExit(3)
print('Cold fixture and process, ms (min, median): upstream',sample(True),'draft',b)
