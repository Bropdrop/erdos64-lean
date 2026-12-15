"""Replay arithmetic and graph controls for the necklace decision theorem."""
from necklace import *

stats=Counter()
max_threshold=0
examples=[]
boundary_examples=[]
for size in range(1,12):
    for values in combinations(range(2,13),size):
        stats['integer_spectra_tested']+=1
        L=tuple(v-1 for v in values)
        period,_=period_data(L)
        if not period:
            mix_t,mix_c=3,0
        elif period%2==0:
            mix_t,mix_c=3,1-(3*min(L))%2
        elif period>1:
            mix_t,mix_c=period,0
        else:
            mix_t=None
        if mix_t is not None:
            assert not powers_hit(repeated_sum(L,mix_t)<<mix_c),(L,mix_t,mix_c)
            stats['mixed_join_residue_witnesses']+=1
        t,kind=constructive_copy_count(values)
        if t is not None:
            assert not powers_hit(repeated_sum(values,t)),(values,t,kind)
            stats['constructive_'+kind]+=1
        h,g=period_data(values)
        if h==g and h>0 and h&(h-1)==0 and max(values)>2*min(values):
            stats['broad_aperiodic_spectra']+=1
            A,B,C,T=bulk_certificate(values)
            max_threshold=max(max_threshold,T)
            bits=1
            for n in range(1,max(T+10,50)+1):
                bits=convolution(bits,A)
                lo,hi=n*min(A)+B,n*max(A)-C
                if lo<=hi:
                    want=((1<<(hi-lo+1))-1)<<lo
                    assert bits&want==want,(values,n,lo,hi)
                    stats['nonempty_bulk_intervals_checked']+=1
                if n>=T:
                    assert powers_hit(bits),(values,n,T)
                    stats['eventual_dyadic_hits_checked']+=1
            if values==(4,7,9):
                exceptions=[n for n in range(3,T) if not powers_hit(repeated_sum(values,n))]
                examples.append({'spectrum':values,'B':B,'C':C,'T':T,'exact_failing_t_before_T':exceptions})
        if h==g and h>0 and h&(h-1)==0 and max(values)==2*min(values):
            stats['boundary_spectra']+=1
            cert=boundary_certificate(values)
            A=cert['A']
            witness=cert['infinite_family_witness_t']
            if witness is not None:
                assert not powers_hit(repeated_sum(A,witness)),cert
                stats['boundary_active_gap_witnesses']+=1
            else:
                bits=1
                for n in range(1,max(200,cert['T0']+50)+1):
                    bits=convolution(bits,A)
                    if n>=cert['T0']:
                        assert powers_hit(bits),(values,cert,n)
                        stats['boundary_eventual_hits_checked']+=1
            if values in [(3,5,6),(3,4,6)]:
                boundary_examples.append(cert)

controls=[]
for ring_size,copies in [(3,5),(5,3)]:
    edges=[]
    for i in range(copies):
        for j in range(ring_size):
            edges.append((i*ring_size+j,i*ring_size+(j+1)%ring_size))
        edges.append((i*ring_size+1,((i+1)%copies)*ring_size))
    adj,cs=all_cycles(ring_size*copies,edges)
    spectrum=sorted(set(map(len,cs)))
    assert not any(n>=4 and n&(n-1)==0 for n in spectrum)
    deficit=sum(max(0,3-len(x)) for x in adj)
    assert deficit>2
    controls.append({'ring_size':ring_size,'copies':copies,'vertices':len(adj),
      'degree_counts':dict(Counter(map(len,adj))),'total_degree_deficit':deficit,
      'complete_cycle_spectrum':spectrum})

result={'status':'PASS','arithmetic_counts':dict(stats),'largest_certified_threshold':max_threshold,
        'broad_spectrum_example':examples,'boundary_examples':boundary_examples,
        'degree_guard_graph_controls':controls}
print(json.dumps(result,indent=2))
(Path(__file__).parent/'NECKLACE_RESULT.json').write_text(json.dumps(result,indent=2)+'\n')
