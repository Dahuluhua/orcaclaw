# SQT completion evaluation

Seven SQT tasks were assessed against ten binary completion items, with five judge repeats per task. The archive contains 35 responses and 350 criterion judgments. Its mean requirement pass rate is 94.00%.

From the release root:

```bash
python -B analysis/reproduce.py --suite sqt --output reproduced/sqt
```

The command uses the original reporting functions and compares twelve CSV reports and the summary JSON with `data/evaluation/sqt/`.

For one new model assessment, use `evaluation/sqt/evaluate_one.py` as documented in `evaluation/README.md`. The full evaluator is `sqt_eval/`; deterministic raw-artifact extraction is implemented in `extraction/sqt_extract.py`. Both expose CLI help. The English prompts and frozen questionnaire retain their original bytes.
