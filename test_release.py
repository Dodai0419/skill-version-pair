import json, re, shlex, subprocess, sys, unittest
from harness import ROOT,CONFIG,observe
class Release(unittest.TestCase):
    def test_parity(self):
        cases=[json.loads(s) for s in (ROOT/'tests/upstream_cases.jsonl').read_text().splitlines()]
        for case in cases:
            self.assertEqual(observe(case['input']),(case['output'],case['exit']))
        print(f'{len(cases)}/{len(cases)} upstream cases matched')
    def test_notice(self):
        self.assertIn(CONFIG['repo'],(ROOT/'NOTICE').read_text(encoding='utf8'))
    def test_examples(self):
        readme=(ROOT/'README.md').read_text(encoding='utf8')
        commands=re.findall(r'^((?:python|node) .+)$',readme,re.M)
        self.assertTrue(commands)
        for line in commands:
            args=shlex.split(line)
            if args[0]=='python': args[0]=sys.executable
            self.assertEqual(subprocess.run(args,cwd=ROOT,capture_output=True).returncode,0)
