from __future__ import annotations
import argparse,csv,hashlib,json
from pathlib import Path
VALID=(0,1)

def read_evidence_metadata(path:Path):
    lines=path.read_text(encoding='utf-8').splitlines()
    if len(lines)<4 or lines[0] != '---' or lines[2] != '---':raise ValueError(f'Malformed evidence bundle: {path}')
    return json.loads(lines[1])

def main()->int:
    ap=argparse.ArgumentParser();ap.add_argument('--output',required=True,type=Path);ap.add_argument('--report',type=Path);ap.add_argument('--require-runs',type=int,default=5);ap.add_argument('--allow-incomplete-runs',action='store_true');args=ap.parse_args();root=args.output.resolve();errors=[]
    cfg=json.loads((root/'run_config.json').read_text(encoding='utf-8'));jobs=int(cfg['jobs']);items_per=int(cfg.get('items_per_task',10));expected=jobs*items_per
    if items_per != 10: errors.append(f"CQE 15x10 protocol requires 10 items_per_task, found {items_per}")
    if cfg.get('score_domain') != [0,1]:errors.append(f"unexpected score domain {cfg.get('score_domain')}")
    if cfg.get('scoring_mode')!=f'unweighted_{items_per}_item_binary':errors.append('wrong scoring_mode')
    if cfg.get('native_weights_applied') is not False:errors.append('native weights must not be applied')
    if cfg.get('evidence_mode') is not None and cfg.get('evidence_mode')!='with_extrac_cqe':errors.append('wrong evidence_mode')
    if float(cfg.get('temperature',-1))!=0.0:errors.append('temperature must be 0')
    if cfg.get('reasoning_effort')!='provider_default':errors.append('reasoning_effort must be provider_default')
    if not args.allow_incomplete_runs and len(cfg.get('runs',[]))!=args.require_runs:errors.append(f"expected {args.require_runs} runs, found {len(cfg.get('runs',[]))}")
    respdir=root/'raw_judge_responses';responses=list(respdir.glob('*.json')) if respdir.is_dir() else []
    if len(responses)!=jobs:errors.append(f'expected {jobs} responses, found {len(responses)}')
    count=0;providers=set()
    for p in responses:
        r=json.loads(p.read_text(encoding='utf-8'));tid=str(r.get('task_id',''));rid=str(r.get('run_id',''));scores=r.get('result',{}).get('scores',[]);expected_ids={f'{tid}_{i:02d}' for i in range(1,items_per+1)};found={str(x.get('item_id')) for x in scores if isinstance(x,dict)}
        if len(scores)!=items_per:errors.append(f'{p.name}: expected {items_per} scores')
        if found!=expected_ids:errors.append(f'{p.name}: item IDs mismatch')
        for row in scores:
            score=row.get('score');count+=1
            if isinstance(score,bool) or score not in VALID:errors.append(f"{p.name}/{row.get('item_id')}: invalid score {score!r}")
        for field,exp in [('questionnaire_digest',cfg.get('questionnaire_digest')),('prompt_digest',cfg.get('prompt_digest')),('metadata_digest',cfg.get('metadata_digest')),('judge_config_digest',cfg.get('judge_config_digest')),('requested_model',cfg.get('model')),('temperature',0.0),('reasoning_effort','provider_default'),('system_label',cfg.get('system_label'))]:
            if r.get(field)!=exp:errors.append(f'{p.name}: {field} mismatch')
        if r.get('evidence_mode')!='with_extrac_cqe':errors.append(f'{p.name}: evidence_mode mismatch')
        providers.add(str(r.get('provider_model','')))
        ep=root/'evidence'/f'run{rid}'/f'{tid}.md'
        if not ep.is_file():errors.append(f'{p.name}: missing evidence {ep}');continue
        try:meta=read_evidence_metadata(ep)
        except Exception as exc:errors.append(str(exc));continue
        body=str(meta.get('text',''));digest=hashlib.sha256(body.encode()).hexdigest()
        if digest!=r.get('evidence_digest') or digest!=meta.get('digest'):errors.append(f'{p.name}: evidence digest mismatch')
        if meta.get('extra_digest')!=r.get('extra_digest'):errors.append(f'{p.name}: extrac_CQE digest mismatch')
    if count!=expected:errors.append(f'expected {expected} item judgments, found {count}')
    for name in ['score_details.csv','task_run_scores.csv','task_summary.csv','run_summary.csv','dimension_summary.csv','item_summary.csv','failed_items.csv','historical_source_token_usage.csv','paper_results_table.csv','summary.json','summary.md']:
        if not (root/name).is_file():errors.append(f'missing report: {name}')
    for name in ['task_run_scores.csv','task_summary.csv','run_summary.csv','paper_results_table.csv']:
        path=root/name
        if path.is_file():
            with path.open(encoding='utf-8-sig',newline='') as handle:
                fields=next(csv.reader(handle),[])
            forbidden=[field for field in fields if 'weight' in field.lower() or 'native_' in field.lower()]
            if forbidden:errors.append(f'{name}: weighted fields are forbidden: {forbidden}')
    result={'status':'PASS' if not errors else 'FAIL','system_label':cfg.get('system_label'),'physical_runs':len(cfg.get('runs',[])),'task_run_units':jobs,'candidate_item_judgments':count,'allowed_scores':[0,1],'scoring_mode':f'unweighted_{items_per}_item_binary','native_weights_applied':False,'evidence_mode':'with_extrac_cqe','model_requested':cfg.get('model'),'provider_models_returned':sorted(providers),'temperature':cfg.get('temperature'),'reasoning_effort':cfg.get('reasoning_effort'),'evidence_char_limit':cfg.get('evidence_char_limit'),'errors':errors}
    text=json.dumps(result,ensure_ascii=False,indent=2);print(text)
    if args.report:args.report.parent.mkdir(parents=True,exist_ok=True);args.report.write_text(text+'\n',encoding='utf-8')
    return 0 if not errors else 1
if __name__=='__main__':raise SystemExit(main())
