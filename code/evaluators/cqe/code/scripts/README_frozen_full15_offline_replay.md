# Frozen full-15 offline replay

`frozen_full15_offline_replay.py` is a post-run, cache-only reproducibility entrypoint for a complete mixed-source 15-task package. It does not load any TMP helper, scientific extractor, API credential, or online judge.

```powershell
python -B code/scripts/frozen_full15_offline_replay.py `
  --merged-root <complete-mixed-package> `
  --output <fresh-independent-output-directory>
```

The output path must not already exist and must not be the package or a path within it. The tool blocks socket connections after imports, reconstructs 150 display views and 375 dry payloads, validates every retained cache response and historical pairing digest, and requires all eight recomputed reports to match the package byte-for-byte.

It does not re-extract scientific source files or make any model request. Its acceptance JSON records the executable SHA-256 used for that replay.
