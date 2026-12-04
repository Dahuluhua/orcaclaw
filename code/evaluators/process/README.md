# Session process evaluation

The frozen v3 experiment contains 75 CQE sessions, 20 process items per session and five judge repeats: 7,500 item judgments. The rubric is `rubric/agent_process_20_v3.md`; the archived results are in `../../data/evaluation/process/`.

From the release root, run:

```bash
python -B analysis/reproduce.py --suite process --output reproduced/process
```

The command copies the archive, rebuilds summaries and compares them with the frozen reports. For a separate raw-session extraction:

```bash
python -B evaluation/process/agent_eval.py --dataset /path/to/CQE15_runs_final --output reproduced/process-extract --mode extract --rubric evaluation/process/rubric/agent_process_20_v3.md
```

This extraction does not call a model. `--mode judge --dry-run` enumerates the judge workload. Live judging requires private model configuration and is separate from the default reproduction command. Preserve the frozen rubric bytes when replaying archived judgments.
