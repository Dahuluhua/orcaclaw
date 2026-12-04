# Supplementary Methods — SQT repeated-judge completion evaluation

This protocol evaluates seven SQT tasks: SQT01, SQT02, SQT03, SQT04, SQT05, SQT06, and SQT07.

The completion questionnaire is `SQT_Completion_Questionnaire_7x10_binary.md`. The SQT02 rubric uses three executable controlled comparisons: nonrelativistic + point nucleus, two-component + point nucleus, and two-component + finite nucleus. The deterministic `extrac_SQT` retrieval rules are synchronized with the final questionnaire, including the SQT02 comparison provenance and the v6 retrieval repairs.

For each task × physical run, deterministic evidence extraction is performed once. The same evidence bundle, frozen task prompt, questionnaire, system prompt, model configuration, and temperature are then submitted to the LLM judge in five independent API calls. Each call returns ten 0/1/N/A completion judgments.

The OpenAI-compatible provider URL and requested judge model are runtime-configured through `SQT_LLM_Eval_7x10/.env`; `.env` is authoritative for `LLM_BASE_URL` and `SQT_JUDGE_MODEL`. Judge temperature is 0 and reasoning effort is provider-default. In the archived final run, the requested model was `deepseek-v4.1-flash` and the provider-returned model string was `deepseek/deepseek-flash`.

For each task × physical run, HCQS is computed separately for each of the five judge repeats, then summarized as the arithmetic mean and sample standard deviation (n-1). FTC is retained per judge repeat and summarized descriptively. For the overall SQT score, a seven-task macro HCQS is first computed independently within each judge repeat; the reported evaluator-repeat result is the mean ± sample standard deviation of the five macro HCQS values. The five LLM calls are evaluator repeats, not physical experimental replicates.

The audit verifies the selected task set, five judge responses per task-run, ten rubric items per response, legal 0/1/N/A values, questionnaire/prompt/judge/evidence digests, runtime requested model, evidence provenance, and required output tables.
