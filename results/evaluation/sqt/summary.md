# SQT LLM 完成度评分结果

- 评估任务：SQT01, SQT02, SQT03, SQT04, SQT05, SQT06, SQT07
- LLM 裁判重复：5 次；同一 evidence/prompt 独立请求。
- 请求模型：deepseek-v4.1-flash
- 宏平均 HCQS（judge-repeat mean ± sample SD）：94.00 ± 0.64
- Pooled item pass rate（5 次均值 ± SD）：94.00% ± 0.64%
- FTC rate（5 次均值 ± SD）：57.14% ± 0.00%

## 分题结果（每个 physical run 内对 5 次 judge 重复取均值/样本 SD）

| run | task | HCQS mean | HCQS SD | FTC mean |
|---|---|---:|---:|---:|
| 1 | SQT01 | 88.00 | 4.47 | 0.000 |
| 1 | SQT02 | 100.00 | 0.00 | 1.000 |
| 1 | SQT03 | 100.00 | 0.00 | 1.000 |
| 1 | SQT04 | 90.00 | 0.00 | 0.000 |
| 1 | SQT05 | 100.00 | 0.00 | 1.000 |
| 1 | SQT06 | 80.00 | 0.00 | 0.000 |
| 1 | SQT07 | 100.00 | 0.00 | 1.000 |
