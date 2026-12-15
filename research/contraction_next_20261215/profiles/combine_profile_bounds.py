"""Combine the independently audited excess screen with the H-spectrum theorem."""

from collections import Counter
from pathlib import Path
import hashlib
import importlib.util
import json

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('profile_excess', HERE/'profile_excess.py')
screen=importlib.util.module_from_spec(spec)
spec.loader.exec_module(screen)


def main():
    source=HERE/'profile_excess.json'
    data=json.loads(source.read_text())
    forbidden_below_twelve={1,2,3,4,5,6,8,9,10,11}
    records=[]
    for row in data['records']:
        h_forced=all(forbidden_below_twelve <= screen.old.forbidden_lengths(s,11)
                     for s in row['spectra_sorted'])
        previous=row['previous_geodesic_screen']
        excess=row['third_terminal_screen']
        combined=screen.first_not_excluded(row['spectra_sorted'],
                                          max(excess['order'],30 if h_forced else 0),row['mode'])
        records.append({'profile':row['profile'],'mode':row['mode'],
                        'all_three_spectra_forced_inside_H':h_forced,
                        'previous_geodesic_screen':previous,
                        'excess_only_screen':excess,'combined_screen':combined})
    summary={}
    for mode in ('general','bipartite','same_part'):
        rows=[r for r in records if r['mode']==mode]
        increments=Counter(r['combined_screen']['order']-r['previous_geodesic_screen']['order'] for r in rows)
        summary[mode]={'profiles':len(rows),'improved_profiles':sum(n for k,n in increments.items() if k>0),
                       'increments':{str(k):v for k,v in sorted(increments.items()) if k>0},
                       'additional_over_excess_screen':sum(r['combined_screen']['order']>r['excess_only_screen']['order'] for r in rows)}
    forced_ids=sorted({r['profile'] for r in records if r['all_three_spectra_forced_inside_H']})
    assert forced_ids==['T059']
    assert [summary[m]['improved_profiles'] for m in ('general','bipartite','same_part')]==[5,21,50]
    result={'status':'PASS','scope':'Combined necessary bounds; surviving orders/triples are not graph constructions.',
            'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'all_H_profile_ids':forced_ids,'summary':summary,'records':records}
    (HERE/'combined_profile_bounds.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','all_H_profile_ids':forced_ids,'summary':summary},indent=2))


if __name__=='__main__':main()
