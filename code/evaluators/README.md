# Evaluation code

Use `analysis/reproduce.py` from the release root to reproduce the archived measurements offline. It does not load credentials or make model requests. Frozen evaluator prompts and questionnaires are preserved because their exact bytes identify cached judgments.

## One-task live example

Install the root `requirements-analysis.txt`. Keep a private environment file outside the repository with:

```dotenv
LLM_API_KEY=your_private_key
LLM_BASE_URL=https://your-provider.example/v1
SQT_JUDGE_MODEL=your_available_model
```

Run from the release root:

```bash
python -B evaluation/sqt/evaluate_one.py --task SQT01 --output reproduced/sqt-one --env-file /path/to/private.env
```

This sends one archived evidence bundle and its ten-item rubric. The request uses temperature 0, a maximum of 8,000 completion tokens and a 120-second timeout. There are no automatic retries. The provider must support an OpenAI-compatible chat-completions API. `--dry-run` writes the request locally without an API call.

The saved response is validated with the original SQT score parser. A new response is separate from the frozen published scores. The bounded example is a connectivity and evaluator check.

## Full evaluator sources

`uqe/protocol_snapshot/uqe_expert_eval_set2/`, `cqe/code/cqe_eval/`, `sqt/sqt_eval/` and `process/agent_eval.py` contain the original pipelines. CLI options specify evidence roots, questionnaires and fresh output directories. Full live execution incurs model requests and is outside the default reproduction command. Baseline raw calculation repositories must be obtained from their original authors to perform new extraction; the published comparison can be replayed using the bundled frozen baseline evidence.
