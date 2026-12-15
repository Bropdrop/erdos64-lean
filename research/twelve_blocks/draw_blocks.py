"""Draw the ten exact canonical twelve-vertex blocks, with no graph simplification.

Inputs: classification.json. Outputs: two PNGs and two text-based SVGs.
Every original vertex and edge is retained. Kernel layouts are only coordinates;
the recorded subdivisions are restored and checked against the canonical graph.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle
import numpy as np


HERE = Path(__file__).resolve().parent
PORT = '#B9DED6'
GROUP_A = '#A9D8F1'
GROUP_B = '#F2C083'
CORE = '#26394B'
EDGE = '#687582'
INK = '#243345'
GRAY = '#5D6B78'

plt.rcParams.update({
    'font.family':'DejaVu Sans',
    'svg.fonttype':'none',
    'svg.hashsalt':'erdos64-twelve-block-atlas',
    'axes.titleweight':'bold',
    'savefig.facecolor':'white',
    'figure.facecolor':'white',
})


def point(radius, degrees):
    theta=math.radians(degrees)
    return np.array([radius*math.cos(theta),radius*math.sin(theta)])


def kernel_layout(kernel_id):
    if kernel_id=='K6-11':
        # Two nested triangles, with radial matching edges 0-5,3-2,4-1.
        return {0:point(1.35,90),3:point(1.35,210),4:point(1.35,330),
                5:point(.62,90),2:point(.62,210),1:point(.62,330)}
    if kernel_id=='K6-12':
        # Alternating K3,3 classes on a hexagon. Its other edges are the chords.
        order=[0,4,2,3,1,5]
        return {v:point(1.35,90+60*i) for i,v in enumerate(order)}
    if kernel_id=='K6-15':
        # K4 with one edge replaced by an inserted parallel pair.
        return {0:np.array([.55,-.70]),5:np.array([-.55,-.70]),
                1:np.array([-1.25,-.70]),2:np.array([0.,1.25]),
                3:np.array([0.,0.]),4:np.array([1.25,-.70])}
    raise ValueError(f'No drawing layout is registered for {kernel_id}')


def route_control(kernel_id,edge,occurrence,positions):
    u,v=edge
    a,b=positions[u],positions[v]
    middle=(a+b)/2
    if kernel_id=='K6-12' and edge in ((1,4),(2,5)):
        delta=b-a
        normal=np.array([-delta[1],delta[0]])/np.linalg.norm(delta)
        # Move the three chord crossings apart; no crossing is a vertex.
        return middle+.55*normal
    if kernel_id=='K6-15' and edge==(0,5) and occurrence==1:
        return middle+np.array([0.,-1.05])
    return middle


def quadratic(a,c,b,parameter):
    return (1-parameter)**2*a+2*(1-parameter)*parameter*c+parameter**2*b


def restored_layout(representative,raw,kernel):
    """Return canonical coordinates and one sampled curve per original edge."""
    kernel_id=kernel['id']
    positions=kernel_layout(kernel_id)
    raw_positions=dict(positions)
    raw_edges=[]
    routes=[]
    next_vertex=6
    occurrences={}
    for edge,length in zip(kernel['edges'],raw['subdivision_lengths']):
        edge=tuple(edge)
        occurrence=occurrences.get(edge,0)
        occurrences[edge]=occurrence+1
        u,v=edge
        control=route_control(kernel_id,edge,occurrence,positions)
        vertices=[u]
        for j in range(1,length):
            raw_positions[next_vertex]=quadratic(positions[u],control,positions[v],j/length)
            vertices.append(next_vertex)
            next_vertex+=1
        vertices.append(v)
        for j,(x,y) in enumerate(zip(vertices,vertices[1:])):
            raw_edges.append(tuple(sorted((x,y))))
            parameters=np.linspace(j/length,(j+1)/length,40)
            curve=np.array([quadratic(positions[u],control,positions[v],p) for p in parameters])
            routes.append((x,y,curve))
    assert next_vertex==12 and raw['leaf_parent'] is None
    assert sorted(raw_edges)==sorted(tuple(e) for e in raw['edges'])
    mapping=raw['to_representative']
    canonical_edges={tuple(sorted((mapping[u],mapping[v]))) for u,v in raw_edges}
    assert canonical_edges=={tuple(e) for e in representative['edges']}
    canonical_positions={mapping[v]:xy for v,xy in raw_positions.items()}
    assert set(canonical_positions)==set(range(12))
    canonical_routes=[(mapping[u],mapping[v],curve) for u,v,curve in routes]
    assert len(canonical_routes)==15
    return canonical_positions,canonical_routes


def node_color(representative,v):
    if representative['degrees'][v]==3:
        return CORE,'white'
    assert representative['degrees'][v]==2
    if representative['id']=='B12-10':
        if v in (0,3,4):
            return GROUP_A,INK
        assert v in (1,2,5)
        return GROUP_B,INK
    return PORT,INK


def draw_graph(ax,representative,positions,routes,large=False):
    for _,_,curve in routes:
        ax.plot(curve[:,0],curve[:,1],color=EDGE,lw=2.0 if large else 1.7,
                zorder=1,solid_capstyle='round')
    radius=.115 if large else .105
    for v in range(12):
        xy=positions[v]
        color,text=node_color(representative,v)
        ax.add_patch(Circle(xy,radius,facecolor=color,edgecolor=INK,
                            linewidth=1.1 if large else .9,zorder=3))
        ax.text(*xy,str(v),ha='center',va='center',fontsize=14 if large else 11.2,
                fontweight='bold',color=text,zorder=4)
    ax.set(xlim=(-1.58,1.58),ylim=(-1.53,1.60),aspect='equal')
    ax.axis('off')


def legend_node(color,label):
    return Line2D([0],[0],marker='o',linestyle='',markersize=10,
                  markerfacecolor=color,markeredgecolor=INK,label=label)


def save(fig,basename,dpi):
    fig.savefig(HERE/f'{basename}.png',dpi=dpi)
    fig.savefig(HERE/f'{basename}.svg',metadata={'Date':None,'Creator':'draw_blocks.py'})
    plt.close(fig)


def main():
    data=json.loads((HERE/'classification.json').read_text())
    representatives=data['representatives']
    assert len(representatives)==10
    kernels={k['id']:k for k in data['kernels']}
    layouts={}
    for representative in representatives:
        members=[g for g in data['raw_graphs']
                 if g.get('representative_id')==representative['id']]
        # Keep every subdivision on the hexagon perimeter when the recorded
        # class has such a presentation. This prevents a crossing from passing
        # through an unrelated vertex; all canonical edges are checked below.
        raw=min(members,key=lambda g:sum(g['subdivision_lengths'][i] for i in (0,4,8))
                if g['kernel_id']=='K6-12' else 0)
        layouts[representative['id']]=restored_layout(representative,raw,kernels[raw['kernel_id']])

    fig,axes=plt.subplots(5,2,figsize=(10.5,23.4))
    fig.subplots_adjust(left=.025,right=.975,bottom=.035,top=.902,wspace=.06,hspace=.15)
    fig.suptitle('Order-12 block atlas',x=.5,y=.985,fontsize=23,fontweight='bold',color=INK)
    fig.text(.5,.966,'Exact canonical graphs · all vertices and edges shown',
             ha='center',va='center',fontsize=12.5,color=GRAY)
    handles=[legend_node(PORT,'Degree-two port'),legend_node(CORE,'Degree-three vertex'),
             legend_node(GROUP_A,'B12-10 port group A: 0, 3, 4'),
             legend_node(GROUP_B,'B12-10 port group B: 1, 2, 5')]
    fig.legend(handles=handles,loc='upper center',bbox_to_anchor=(.5,.952),
               ncol=2,frameon=False,fontsize=10.3,columnspacing=2.5,handletextpad=.6)
    for ax,representative in zip(axes.flat,representatives):
        draw_graph(ax,representative,*layouts[representative['id']])
        ax.set_title(representative['id'],fontsize=16,color=INK,pad=10)
    fig.text(.5,.018,'Only labeled circles are vertices; line crossings do not join edges.',
             ha='center',va='center',fontsize=10.5,color=GRAY)
    save(fig,'block_atlas_12',160)

    representative=next(r for r in representatives if r['id']=='B12-10')
    fig,ax=plt.subplots(figsize=(7.8,8.6))
    fig.subplots_adjust(left=.045,right=.955,bottom=.15,top=.86)
    draw_graph(ax,representative,*layouts['B12-10'],large=True)
    fig.suptitle('B12-10',x=.5,y=.972,fontsize=25,fontweight='bold',color=INK)
    fig.text(.5,.929,'Port groups A and B, with canonical vertex labels',
             ha='center',va='center',fontsize=12.5,color=GRAY)
    fig.legend(handles=[legend_node(GROUP_A,'Port group A: 0, 3, 4'),
                        legend_node(GROUP_B,'Port group B: 1, 2, 5'),
                        legend_node(CORE,'Degree three')],
               loc='lower center',bbox_to_anchor=(.5,.075),ncol=3,
               frameon=False,fontsize=10.0,handletextpad=.5,columnspacing=1.2)
    fig.text(.5,.037,'Line crossings are not vertices.',ha='center',va='center',fontsize=10.5,color=GRAY)
    save(fig,'B12-10',200)
    print(json.dumps({'status':'PASS','graphs_drawn':10,'vertices_per_graph':12,'edges_per_graph':15,
        'canonical_labels_verified':True,'selected_split':[[0,3,4],[1,2,5]],
        'files':[str(HERE/f'{name}.{suffix}') for name in ('block_atlas_12','B12-10')
                 for suffix in ('png','svg')]},indent=2))


if __name__=='__main__':
    main()
