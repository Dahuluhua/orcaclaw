# UQE fixed-selection evaluation

The reference experiment pairs five ORCACLAW runs with five selected El Agente Q outputs per task. The selected source runs are fixed in `data/evaluation/uqe/pairing_manifest_best5_60rows.csv`. Five judge repeats assess each pair.

From the release root:

```bash
python -B analysis/reproduce.py --suite uqe --output reproduced/uqe
```

The command validates the 300 stored responses, reconstructs 6,000 item judgments and compares ten CSV reports. Judge repeats are averaged within each run before the five run-level scores are summarized. Sample standard deviation uses n−1. Baseline aggregate slots combine task-specific source runs; they are descriptive composites.

The original extraction/judging package is `protocol_snapshot/uqe_expert_eval_set2/`. New baseline extraction requires the original baseline raw files. Offline reproduction uses the included frozen evidence and requires no credentials.
