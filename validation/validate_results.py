"""Validate frozen Kaggle artifacts and optionally compare a separate regenerated results directory.

Usage: python validation/validate_results.py [path/to/generated_outputs/results]
Only Python standard library required. Never overwrites the original results.
"""
import csv, json, math, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / 'results'
def read(path):
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))
def wilson(k, n, z=1.959963984540054):
    p=k/n; d=1+z*z/n
    center=(p+z*z/(2*n))/d
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return max(0.,center-half),min(1.,center+half)
def verify(directory):
    metrics=read(directory/'metrics.csv')
    assert len(metrics)==9
    assert len({(r['Experiment'],r['Model']) for r in metrics})==9
    ci=[]
    for r in metrics:
        tn,fp,fn,tp=(int(r[k]) for k in ('TN','FP','FN','TP'))
        assert tn+fp==53 and fn+tp==26
        total=tn+fp+fn+tp
        acc=(tp+tn)/total; prec=tp/(tp+fp) if tp+fp else 0.; rec=tp/(tp+fn)
        f1=2*prec*rec/(prec+rec) if prec+rec else 0.
        for col,val in [('Accuracy',acc),('Precision',prec),('Recall',rec),('F1-score',f1)]:
            assert math.isclose(float(r[col]),val,abs_tol=1e-9), (r,col)
        assert 0<=float(r['ROC-AUC'])<=1
        for metric,k,n in [('Accuracy',tp+tn,total),('Recall',tp,tp+fn)]:
            lo,hi=wilson(k,n)
            ci.append({'Experiment':r['Experiment'],'Model':r['Model'],'Metric':metric,'Successes':k,'Trials':n,'Estimate':k/n,'Lower95':lo,'Upper95':hi})
    grid=read(directory/'grid_search_results.csv')
    assert len(grid)==207
    for stage in 'ABC':
        for model,n in [('Random Forest',24),('Neural Network',45)]:
            assert sum(r['Experiment']==stage and r['Model']==model for r in grid)==n
    split=read(directory/'train_test_split.csv')
    assert len(split)==395 and len({r['Row_Index'] for r in split})==395
    assert sum(r['Partition']=='Train' for r in split)==316
    assert sum(r['Partition']=='Test' for r in split)==79
    assert len(list((directory/'figures').glob('*.png')))==10
    assert len(json.loads((directory/'best_parameters.json').read_text()))==6
    return metrics, split, ci
def main():
    original, split, ci=verify(ORIGINAL)
    print('PASS: 9 result rows, all confusion-derived metrics, 207 grid candidates, 395 unique partition rows, 10 figures, 6 final configurations.')
    best=next(r for r in ci if r['Experiment']=='C' and r['Model']=='Random Forest' and r['Metric']=='Accuracy')
    recall=next(r for r in ci if r['Experiment']=='C' and r['Model']=='Random Forest' and r['Metric']=='Recall')
    for r in (best,recall):
        print(f"{r['Metric']}: {100*r['Estimate']:.2f}%; Wilson 95% CI {100*r['Lower95']:.2f}–{100*r['Upper95']:.2f}%")
    if len(sys.argv)>1:
        regenerated, new_split, _=verify(Path(sys.argv[1]))
        print('Independent output validation: PASS')
        print('Exact partition match:', {(r['Row_Index'],r['Partition']) for r in split}=={(r['Row_Index'],r['Partition']) for r in new_split})
        new={(r['Experiment'],r['Model']):r for r in regenerated}
        for r in original:
            key=(r['Experiment'],r['Model']); other=new[key]
            delta=100*(float(other['F1-score'])-float(r['F1-score']))
            print(f"{key[0]:s} / {key[1]:s}: F1 difference {delta:+.4f} percentage points")
    return ci
if __name__=='__main__':
    main()
