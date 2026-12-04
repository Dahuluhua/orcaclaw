"""Offline read-only reproduction of the delivered planning-count supplement."""
import argparse,csv,hashlib,json,statistics
from pathlib import Path
from collections import defaultdict

def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def main():
    ap=argparse.ArgumentParser(description='Recompute planning totals from the frozen message ledger');ap.parse_args()
    base=Path(__file__).resolve().parents[3]/'results'/'action_statistics'/'planning'
    ledger=rows(base/'evidence'/'planning_message_ledger.csv')
    runs=rows(base/'details'/'planning_by_run.csv')
    expected=rows(base/'details'/'planning_summary.csv')
    counts=defaultdict(int);seen=set();anchors=set()
    for r in ledger:
        k=(r['session_id'],int(r['source_line']));assert k not in seen;seen.add(k)
        n=int(r['planning_episode_count']);assert n in (0,1)
        assert (n==1)==(r['disposition']=='anchor')
        counts[r['session_id']]+=n
        if n:anchors.add(k)
    for r in ledger:
        if r['disposition']=='merged':assert (r['session_id'],int(r['merged_to_line'])) in anchors
    valid=[r for r in runs if r['coverage_status']=='observed']
    for r in valid:assert counts[r['session_id']]==int(r['planning_task_episode_count'])
    q=defaultdict(list)
    for r in valid:q[(r['dataset'],r['task'])].append(r)
    outputs=[]
    for e in expected:
        ds=e['dataset'];subset=[r for r in valid if ds=='ALL' or r['dataset']==ds]
        qs=[g for (d,t),g in q.items() if ds=='ALL' or d==ds]
        z={k:e[k] for k in ['dataset','level']}
        for metric in ['planning_task_episode_count','substantive_plan_change_count']:
            vals=[float(r[metric]) for r in subset]
            if e['level']=='total':value=sum(vals)
            elif e['level']=='run_weighted_mean':value=statistics.mean(vals)
            else:value=statistics.mean(statistics.mean(float(r[metric]) for r in g) for g in qs)
            assert abs(value-float(e[metric]))<1e-10
            z[metric]=value
        outputs.append(z)
    checks={'assistant_messages':len(ledger),'observed_sessions':len(valid),'valid_questions':len(q),'planning_episodes':len(anchors),'substantive_changes':sum(float(r['substantive_plan_change_count']) for r in valid)}
    assert checks['assistant_messages']==7115 and checks['observed_sessions']==142 and checks['valid_questions']==34 and checks['substantive_changes']==53
    print(json.dumps({'status':'PASS','checks':checks,'recomputed':outputs},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
