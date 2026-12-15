"""Independent graph-side check of every compressed order-12 transfer.

Shares the mathematical template universe and state enumeration with transfer.py.
Checks local signatures with separately implemented weighted DFS, then checks
every retained-state/template transition on its actual unweighted adjacency
graph. A temporary C++17 backend keeps the full check practical; no sampling.
"""
from __future__ import annotations

from collections import Counter
import ctypes as C
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('twelve_transfer', HERE/'transfer.py')
transfer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(transfer)
t = transfer.t

CPP = r'''
#include <cstdint>
#include <algorithm>

struct Local {
    int size;
    uint64_t adj[12];
    int input[3];
    int output[3];
};
static_assert(sizeof(Local)==128,"unexpected ABI");

static const uint64_t *g;
static int root, maxdepth, found;
static bool cycle_dfs(int v, uint64_t seen, int depth) {
    if ((depth==3 || depth==7 || depth==15) && (g[v] & (uint64_t(1)<<root))) {
        found=depth+1;
        return true;
    }
    if (depth>=maxdepth) return false;
    uint64_t options=g[v] & ~seen;
    while(options) {
        uint64_t bit=options & -options; options^=bit;
        if(cycle_dfs(__builtin_ctzll(bit),seen|bit,depth+1)) return true;
    }
    return false;
}
static int finish;
static uint32_t path_mask;
static void path_dfs(int v, uint64_t seen, int depth) {
    if(v==finish) {path_mask |= uint32_t(1)<<(depth+2); return;}
    if(depth==14) return;
    uint64_t options=g[v] & ~seen;
    while(options) {
        uint64_t bit=options & -options; options^=bit;
        path_dfs(__builtin_ctzll(bit),seen|bit,depth+1);
    }
}

extern "C" int inspect(int old_n, const uint64_t *old_graph, const int *old_ends,
                       const Local *local, uint64_t *out, int *ends, uint32_t *spectra) {
    int n=old_n+local->size;
    if(n>63 || local->size>12) return -1;
    for(int i=0;i<old_n;i++) out[i]=old_graph[i];
    for(int i=0;i<local->size;i++) out[old_n+i]=local->adj[i]<<old_n;
    for(int i=0;i<3;i++) {
        int at=local->input[i], from=old_ends[i];
        if(at>=0 && from>=0) {
            int to=old_n+at;
            if(from>=old_n || (out[from] & (uint64_t(1)<<to))) return -2;
            out[from] |= uint64_t(1)<<to;
            out[to] |= uint64_t(1)<<from;
        }
        int code=local->output[i];
        ends[i]=code>=0 ? old_n+code : old_ends[-code-1];
    }
    if(ends[0]==ends[1] || ends[0]==ends[2] || ends[1]==ends[2]) return -3;
    for(int i=0;i<n;i++) if(__builtin_popcountll(out[i])>3 || (out[i]&(uint64_t(1)<<i))) return -4;
    g=out;
    maxdepth=n>=16?15:(n>=8?7:(n>=4?3:-1));
    if(maxdepth>=0) for(root=old_n;root<n;root++) {
        if(cycle_dfs(root,uint64_t(1)<<root,0)) return found;
    }
    const int pairs[3][2]={{0,1},{0,2},{1,2}};
    for(int i=0;i<3;i++) {
        int a=ends[pairs[i][0]],b=ends[pairs[i][1]];
        if(a<0 || b<0) {spectra[i]=0;continue;}
        finish=b;path_mask=0;
        path_dfs(a,uint64_t(1)<<a,0);
        spectra[i]=path_mask;
    }
    return 0;
}

// A second DFS for the weighted local interfaces, with a required virtual edge.
static int wa[24][4], ww[24][4], wd[24], target, extra_a,extra_b;
static bool require_extra;
static uint32_t weighted_mask;
static void weighted_dfs(int v,uint64_t seen,int length,bool used) {
    if(v==target) {
        if(!require_extra || used) weighted_mask|=uint32_t(1)<<length;
        return;
    }
    for(int i=0;i<wd[v];i++) {
        int w=wa[v][i], next_length=length+ww[v][i];
        if(next_length<=16 && !(seen&(uint64_t(1)<<w)))
            weighted_dfs(w,seen|(uint64_t(1)<<w),next_length,used);
    }
    int w=-1;
    if(require_extra && v==extra_a) w=extra_b;
    if(require_extra && v==extra_b) w=extra_a;
    if(w>=0 && !(seen&(uint64_t(1)<<w)))
        weighted_dfs(w,seen|(uint64_t(1)<<w),length,true);
}
static uint32_t weighted_path(int start,int end,int a=-1,int b=-1) {
    target=end;extra_a=a;extra_b=b;require_extra=a>=0;weighted_mask=0;
    weighted_dfs(start,uint64_t(1)<<start,0,false);
    return weighted_mask;
}
extern "C" int local_signature(int n,int m,const int *edges,uint32_t *result) {
    if(n>24) return -1;
    std::fill(wd,wd+24,0);
    for(int i=0;i<m;i++) {
        int a=edges[3*i],b=edges[3*i+1],w=edges[3*i+2];
        if(a<0||b<0||a>=n||b>=n||wd[a]>=4||wd[b]>=4||w<0||w>1) return -2;
        wa[a][wd[a]]=b;ww[a][wd[a]++]=w;
        wa[b][wd[b]]=a;ww[b][wd[b]++]=w;
    }
    const int pairs[3][2]={{0,1},{0,2},{1,2}};
    for(int i=0;i<3;i++) {
        result[i]=weighted_path(pairs[i][0],pairs[i][1]);
        result[3+i]=weighted_path(3+pairs[i][0],3+pairs[i][1]);
        for(int j=0;j<3;j++)
            result[6+3*i+j]=weighted_path(3+pairs[i][0],3+pairs[i][1],pairs[j][0],pairs[j][1]);
    }
    return 0;
}
'''


class Local(C.Structure):
    _fields_ = [('size',C.c_int),('adj',C.c_uint64*12),
                ('input',C.c_int*3),('output',C.c_int*3)]


def physical_template(size,n,edges):
    assert size==n-6 and C.sizeof(Local)==128
    local=Local()
    local.size=size
    for i in range(3):
        local.input[i]=-1
        local.output[i]=-99
    for a,b,weight in edges:
        if a>=6 and b>=6:
            assert weight==1
            local.adj[a-6]|=1<<(b-6)
            local.adj[b-6]|=1<<(a-6)
        elif a<3 and b>=6:
            assert weight==0 and local.input[a]==-1
            local.input[a]=b-6
        elif a<3 and 3<=b<6:
            assert weight==0
            local.output[b-3]=-a-1
        elif a>=6 and 3<=b<6:
            assert weight==1
            local.output[b-3]=a-6
        else:
            raise AssertionError((a,b,weight))
    assert all(x!=-99 for x in local.output)
    return local


def main():
    start=time.monotonic()
    compiler=shutil.which('c++') or shutil.which('g++')
    if compiler is None:
        raise RuntimeError('A C++17 compiler is required for the complete graph-side check.')
    with tempfile.TemporaryDirectory(prefix='erdos12-graph-check-') as directory:
        directory=Path(directory)
        source=directory/'backend.cpp'
        library=directory/'backend.so'
        source.write_text(CPP)
        subprocess.run([compiler,'-O3','-std=c++17','-fPIC','-shared',str(source),'-o',str(library)],check=True)
        backend=C.CDLL(str(library))
        u64p=C.POINTER(C.c_uint64);ip=C.POINTER(C.c_int);u32p=C.POINTER(C.c_uint32)
        backend.inspect.argtypes=[C.c_int,u64p,ip,C.POINTER(Local),u64p,ip,u32p]
        backend.inspect.restype=C.c_int
        backend.local_signature.argtypes=[C.c_int,C.c_int,ip,u32p]
        backend.local_signature.restype=C.c_int
        signatures,raw_counts=transfer.compile_templates(12)
        native_keys={}
        raw_native_keys={}
        output_signature=(C.c_uint32*15)()
        for label,size,bypass,flag,n,edges in transfer.templates(12):
            flat=(C.c_int*(3*len(edges)))(*(x for edge in edges for x in edge))
            assert backend.local_signature(n,len(edges),flat,output_signature)==0
            out=tuple(output_signature)
            key=(bypass,flag,out[:3],out[3:6],tuple(out[6+3*i:9+3*i] for i in range(3)))
            data=native_keys.setdefault(key,{'sizes':set(),'labels':set()})
            data['sizes'].add(size);data['labels'].add(label)
            raw_native_keys[(label,size,n,edges)]=key
        assert set(native_keys)==set(signatures),'local signature universe mismatch'
        for key,record in signatures.items():
            assert native_keys[key]['sizes']==record['sizes']
            assert native_keys[key]['labels']==record['labels']
            assert raw_native_keys[record['representative']]==key
        templates=[(key,physical_template(size,n,edges),label)
                   for key,record in signatures.items()
                   for label,size,n,edges in [record['representative']]]
        print('local signatures independently verified',sum(raw_counts.values()),len(templates),flush=True)

        graph_array=C.c_uint64*64
        end_array=C.c_int*3
        states={(-1,0,0,0):(0,graph_array(),end_array(-1,-2,-3))}
        graph_out=graph_array();ends_out=end_array();spectra_out=(C.c_uint32*3)()
        rows=[];hits=Counter();total=accepted_total=0;max_order=0;max_survivor_order=0
        for depth in range(1,10):
            nxt={};tested=accepted=0
            for state,(old_n,graph,ends) in states.items():
                for key,local,label in templates:
                    if key[0]>=0 and key[0]==state[0]:
                        continue
                    tested+=1
                    prediction=t.step(state,key)
                    actual=backend.inspect(old_n,graph,ends,C.byref(local),graph_out,ends_out,spectra_out)
                    assert actual>=0,('graph construction error',actual,depth,state,label)
                    assert bool(actual)==(prediction is None),('cycle decision mismatch',depth,state,label,key,actual,prediction)
                    new_n=old_n+local.size
                    max_order=max(max_order,new_n)
                    if actual:
                        hits[actual]+=1
                        continue
                    accepted+=1
                    max_survivor_order=max(max_survivor_order,new_n)
                    actual_spectra=tuple(spectra_out)
                    assert prediction[1:]==actual_spectra,('path spectrum mismatch',depth,state,label,prediction,actual_spectra)
                    permutation=min(t.PERMS,key=lambda p:t.reorder(prediction,p))
                    canonical=t.reorder(prediction,permutation)
                    if canonical not in nxt:
                        nxt[canonical]=(new_n,graph_array(*graph_out[:new_n]),
                                        end_array(*(ends_out[i] for i in permutation)))
            row={'depth':depth,'tested':tested,'accepted':accepted,'states':len(nxt)}
            rows.append(row);total+=tested;accepted_total+=accepted
            print(json.dumps(row),flush=True)
            states=nxt
            if not states:
                break
        assert not states,'search did not exhaust by depth nine'
        reference=json.loads((HERE/'transfer12.json').read_text())
        expected=[{k:row[k] for k in ('depth','tested','accepted','states')}
                  for row in reference['rows'] if row['depth']]
        assert rows==expected,('search totals mismatch',rows,expected)
        result={'status':'PASS','maximum_block_order':12,'cap':16,'sampled':False,
            'raw_templates_checked':sum(raw_counts.values()),'distinct_signatures_checked':len(templates),
            'compressed_transitions_checked':total,'surviving_transitions':accepted_total,
            'terminal_pair_spectra_checked':3*accepted_total,'first_found_cycle_lengths':dict(sorted(hits.items())),
            'maximum_expanded_graph_order':max_order,'maximum_survivor_graph_order':max_survivor_order,
            'rows':rows,'elapsed_seconds':round(time.monotonic()-start,6),
            'scope':'Every compressed transition on one actual graph representative per canonical state; all raw local signatures also independently checked. Shares template generation and state enumeration; not independent full raw graph enumeration.',
            'sha256':{str(path.relative_to(HERE.parents[1])):hashlib.sha256(path.read_bytes()).hexdigest()
                      for path in [HERE/'graph_check.py',HERE/'transfer.py',HERE/'representatives.json',
                                   HERE/'transfer12.json',HERE.parents[1]/'research/independent091/verify.py']}}
        (HERE/'graph_check_result.json').write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k not in ('rows','sha256')},indent=2),flush=True)


if __name__=='__main__':
    main()
