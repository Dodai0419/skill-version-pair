---
name: skill-version-pair
description: "Check or synchronize both Claude plugin version fields with package.json while preserving manifest formatting."
---

Use this tool to check or synchronize both Claude plugin version fields with package.json while preserving manifest formatting.

Run `node versions.mjs --check` from the target package root to inspect both manifests. Omit --check to synchronize version text. The marketplace target is its first plugin entry. The check returns 1 on drift.

Run `python demo.py` from the cloned repository for an offline example.
