# CQE 15×10 Judge5

This project prepares five-replica paired judging from its packaged frozen 15-task common evidence.

The active protocol contains 15 tasks, five physical runs, and five model-judge replicas per task/run. It prepares 375 uniquely identified paired jobs in the form `CQExx__runN__judgeJ`.

Each replica receives the same task prompt, ten-item rubric, A/B ordering, and the full rendered candidate evidence view for its task/run. The judge identity exists only in job identity and raw storage; it is not inserted into the user prompt and no previous replica response is supplied.

The paired evidence files are neutral display views. Their front matter records separate source-bundle, frozen-index, and display digests. The frozen common evidence holds the complete scientific source index; the fixed wrapper plus that index reconstruct the source bundle. The display transform replaces each source criterion heading with a stable `E001`–`E030` reference and a neutral scientific topic, removes the `critical=True/False` heading suffix, and neutralizes the metadata-declared source-index title to `Scientific evidence index: CQExx`. It retains every scientific payload in source order. Pair prompts use that same complete rendered display body, and a display or source change invalidates prepared-job/cache provenance.

## Safe preparation

The PowerShell runner prepares inputs by default. `ResultsRoot` defaults to the project-local Judge5 results root; `FrozenResults` is required only for its initial staging. It stages frozen common evidence only when the new results root does not yet exist, then creates 150 reusable evidence files and a 375-row job manifest. It never runs extraction, scientific calculations, or LLM judging unless `-ExecuteJudge` is given.

    .\run_cqe_judge5.ps1 -EiDataset '...CQEEI source root...' -OcDataset '...ORCACLAW source root...'

For first-time staging only, add `-FrozenResults '...CQE_CQEEI_vs_ORCACLAW_15x10_results'`. Live requests require both `-ExecuteJudge` and an explicit `-EnvFile`. Successful raw records are stored independently by full pair ID. Invalid responses and format-recovery attempts are retained under `paired_eval/audit/judge_attempts` without request credentials.

## Aggregation

The Judge5 reporter accepts only 375 complete raw responses. It rejects a missing or duplicate judge, non-integer/bool/float/string scores, task/run/judge identity mismatches, changed source digests, or disagreement between `raw_content` and `result`.

It retains 7,500 raw 0/1 candidate-item judgments in `judge5_binary_details.csv`, then writes 1,500 means in `judge5_item_means.csv`. Means occur only in increments of 0.2. Reasons remain raw-record fields and are never concatenated or averaged. Any standard deviation is calculated over the five physical runs after Judge5 averaging, not over 25 run×judge combinations.

