# skill-version-pair

[![CI](https://github.com/Dodai0419/skill-version-pair/actions/workflows/ci.yml/badge.svg)](https://github.com/Dodai0419/skill-version-pair/actions/workflows/ci.yml)

**Check or synchronize both Claude plugin version fields with package.json while preserving manifest formatting.**

![Actual offline demo output](output.svg)

Works with **Claude Code** and **Codex**. MIT licensed prototype.

## Quick start

Clone the repository and run the offline fixture with Python 3.11, with Node 22 or later on PATH.

```bash
python demo.py
```

```text
plugin.json version is 1.2.3 (already in sync)
marketplace.json version is 1.2.3 (already in sync)
```

## The problem

Run `node versions.mjs --check` from the target package root to inspect both manifests. Omit --check to synchronize version text. The marketplace target is its first plugin entry. The check returns 1 on drift.

## The solution

| Task | Behavior |
|---|---|
| Run the selected operation | The implementation is contained in `versions.mjs`. |
| Compare results | Replay captured upstream outputs, exit codes and applicable file contents. |

## Use with Claude Code

```bash
/plugin marketplace add Dodai0419/skill-version-pair
/plugin install skill-version-pair@skill-version-pair
```

## Use with Codex

Load the local plugin from the cloned repository using the included marketplace manifest. Alternatively copy the skill:

```bash
cp -r skills/skill-version-pair ~/.codex/skills/
```

## Benchmarks

Run `python bench.py` offline. It prints physical source lines including comments and blank lines, then times five cold CLI executions including fixture setup. The reference is the pinned upstream script, which also contains any operations beyond the selected scope. The draft count covers its complete production CLI. Test and demo scaffolding are excluded for both.

| Measure | Upstream | Draft |
|---|---:|---:|
| Source lines | 52 | 32 |
| Same output as upstream | reference | 30/30 cases |
| External runtime packages for selected feature | 0 | 0 |

The measured improvement is code size. Timing depends on filesystem and process startup. Regenerate the shipped corpus with `python reference/record.py`. The JSONL contains all inputs and unmodified expected outputs.

## Inspired by

[mattpocock/skills](https://github.com/mattpocock/skills/blob/dc4eb4d7e5e8c7a6720fb10d7823984ad11b49bf/scripts/sync-plugin-version.mjs) provides the reference behavior at commit `dc4eb4d7e5e8`.

## Roadmap

- Replay the corpus when updating the pinned reference.

## License

MIT. The full upstream license and attribution are included.
The drift diagnostic quotes the original upstream script path. To apply the update, run the shipped versions.mjs with Node from your target package directory, using its absolute path.
