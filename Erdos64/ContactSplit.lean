module

public import Erdos64.ContactStar

/-!
# Two replacement vertices and all possible openings

When a dyadic cycle meets both new vertices but misses the edge
between them, the two paths that remain have disjoint supports.
-/

@[expose] public section
namespace Erdos64

open SimpleGraph ContactStar

namespace ContactSplit

variable {V : Type} {H : SimpleGraph V} {A : Finset V}

private theorem project {x y : Option V} (p : (extension H A).Walk x y)
    (avoid : none ∉ p.support) :
    ∃ a b : V, x = some a ∧ y = some b ∧
      ∃ q : H.Walk a b, q.support.map some = p.support := by
  induction p with
  | @nil v =>
    cases v with
    | none => exact (avoid (by simp)).elim
    | some a => exact ⟨a,a,rfl,rfl,.nil,rfl⟩
  | @cons x y z e p ih =>
    rw [Walk.support_cons, List.mem_cons, not_or] at avoid
    obtain ⟨a,b,rfl,rfl,q,hq⟩ := ih avoid.2
    cases x with
    | none => exact (avoid.1 rfl).elim
    | some x =>
      have h : H.Adj x a := e
      exact ⟨x,b,rfl,rfl,.cons h q,by simp only [Walk.support_cons,List.map_cons,hq]⟩

private theorem away {a b : V} (p : (extension H A).Walk (some a) (some b))
    (hp : p.IsPath) (avoid : none ∉ p.support) :
    ∃ q : H.Walk a b, q.IsPath ∧ q.length = p.length ∧ q.support.map some = p.support := by
  obtain ⟨x,y,hx,hy,q,hq⟩ := project p avoid
  cases Option.some.inj hx
  cases Option.some.inj hy
  have h := hp.support_nodup
  rw [← hq, List.nodup_map_iff (Option.some_injective V)] at h
  exact ⟨q, (Walk.isPath_def _).mpr h,
    by simpa only [List.length_map, Walk.length_support, Nat.add_right_cancel_iff]
      using congrArg List.length hq, hq⟩

private theorem arm {y : V} (p : (extension H A).Walk none (some y)) (hp : p.IsPath) :
    ∃ (x : V) (q : H.Walk x y), x ∈ A ∧ q.IsPath ∧ q.length + 1 = p.length ∧
      q.support.map some = p.support.tail := by
  cases p with
  | @cons _ w _ e p =>
    cases w with
    | none => exact (e.ne rfl).elim
    | some w =>
      obtain ⟨hp',ha⟩ := (Walk.cons_isPath_iff ..).mp hp
      obtain ⟨q,hq,hl,hs⟩ := away p hp' ha
      exact ⟨w,q,e,hq,by simp [hl],by simpa only [Walk.support_cons,List.tail_cons] using hs⟩

private theorem split {x y : V} (p : (extension H A).Walk (some x) (some y))
    (hp : p.IsPath) (hit : none ∈ p.support) :
    ∃ (a b : V) (q : H.Walk a x) (r : H.Walk b y),
      a ∈ A ∧ b ∈ A ∧ q.IsPath ∧ r.IsPath ∧ q.support.Disjoint r.support ∧
      q.length + r.length + 2 = p.length := by
  classical
  let l := p.takeUntil none hit
  let t := p.dropUntil none hit
  have he : l.append t = p := p.take_spec hit
  have hh : (l.append t).IsPath := he.symm ▸ hp
  obtain ⟨a,q,ha,hq,hql,hqs⟩ := arm l.reverse hh.of_append_left.reverse
  obtain ⟨b,r,hb,hr,hrl,hrs⟩ := arm t hh.of_append_right
  refine ⟨a,b,q,r,ha,hb,hq,hr,List.disjoint_left.mpr ?_,?_⟩
  · intro v hv hw
    have hd := (Walk.isPath_append l t).mp hh
    have hm : some v ∈ l.reverse.support.tail := hqs ▸ List.mem_map_of_mem hv
    have hn : some v ∈ t.support.tail := hrs ▸ List.mem_map_of_mem hw
    have hs : some v ∈ l.reverse.support := List.mem_of_mem_tail hm
    rw [Walk.support_reverse,List.mem_reverse] at hs
    exact List.disjoint_left.mp hd.2.2 hs hn
  · have hlen : l.length + t.length = p.length := by rw [← Walk.length_append,he]
    rw [Walk.length_reverse] at hql
    omega

variable [DecidableEq V]

private def contacts (B : Finset V) (j : Bool) : Finset (Option V) :=
  if j then insert none (B.image some) else B.image some

private theorem mem_some {B : Finset V} {j : Bool} {x : V} :
    some x ∈ contacts B j ↔ x ∈ B := by
  cases j <;> simp [contacts]

private theorem mem_none {B : Finset V} {j : Bool} :
    none ∈ contacts B j ↔ j = true := by
  cases j <;> simp [contacts]

private theorem count (B : Finset V) (j : Bool) :
    (contacts B j).card = B.card + (if j then 1 else 0) := by
  have he := Finset.card_image_of_injective B (Option.some_injective V)
  have ho : none ∉ B.image some := by simp
  cases j <;> simp [contacts,he,ho]

end ContactSplit

open ContactSplit

/-- Attach one vertex to A and a second to B, joining the new vertices
when j is true. The two contact sets may overlap. In that case a crossing
path can have length zero. In the two-path conclusion the supports are
disjoint, including their endpoints. -/
theorem contact_split_paths {V : Type} [Fintype V] [DecidableEq V] (H : SimpleGraph V)
    [DecidableRel H.Adj] (A B : Finset V) (j : Bool)
    (hf : ¬ HasDyadicCycle H) (hb : OneDeficitBound (Fintype.card V + 3))
    (hd : (∑ x : V, (3 - (H.degree x + (if x ∈ A then 1 else 0) +
        (if x ∈ B then 1 else 0)))) +
        (3 - (A.card + if j then 1 else 0)) + (3 - (B.card + if j then 1 else 0)) ≤ 1) :
    (∃ (k : ℕ) (x y : V) (p : H.Walk x y), 2 ≤ k ∧
      ((x ∈ A ∧ y ∈ A) ∨ (x ∈ B ∧ y ∈ B)) ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k) ∨
    (j = true ∧ ∃ (k : ℕ) (x y : V) (p : H.Walk x y),
      2 ≤ k ∧ x ∈ A ∧ y ∈ B ∧ p.IsPath ∧ p.length + 3 = 2^k) ∨
    (∃ (k : ℕ) (a b x y : V) (p : H.Walk a x) (q : H.Walk b y),
      2 ≤ k ∧ a ∈ A ∧ b ∈ A ∧ x ∈ B ∧ y ∈ B ∧ p.IsPath ∧ q.IsPath ∧
      p.support.Disjoint q.support ∧ p.length + q.length + 4 = 2^k) := by
  classical
  by_cases first : HasDyadicCycle (extension H A)
  · obtain ⟨k,x,y,p,hk,hx,hy,hxy,hp,hl⟩ := open_extension H A hf first
    exact .inl ⟨k,x,y,p,hk,.inl ⟨hx,hy⟩,hxy,hp,hl⟩
  have hd' : (∑ x : Option V, (3 - ((extension H A).degree x +
      if x ∈ contacts B j then 1 else 0))) + (3 - (contacts B j).card) ≤ 1 := by
    rw [Fintype.sum_option, degree_root, count, add_comm (3 - _ : ℕ)]
    simpa only [degree_old, mem_some, mem_none] using hd
  obtain ⟨k,u,v,p,hk,hu,hv,huv,hp,hl⟩ :=
    contact_star_path (extension H A) (contacts B j) first (by rwa [Fintype.card_option]) hd'
  cases u with
  | none =>
    cases v with
    | none => exact (huv rfl).elim
    | some y =>
      obtain ⟨x,q,hx,hq,he,_⟩ := arm p hp
      exact .inr (.inl ⟨mem_none.mp hu,k,x,y,q,hk,hx,mem_some.mp hv,hq,by omega⟩)
  | some x =>
    cases v with
    | none =>
      obtain ⟨y,q,hy,hq,he,_⟩ := arm p.reverse hp.reverse
      rw [Walk.length_reverse] at he
      exact .inr (.inl ⟨mem_none.mp hv,k,y,x,q,hk,hy,mem_some.mp hu,hq,by omega⟩)
    | some y =>
      by_cases hit : none ∈ p.support
      · obtain ⟨a,b,q,r,ha,hb',hq,hr,hs,he⟩ := ContactSplit.split p hp hit
        exact .inr (.inr ⟨k,a,b,x,y,q,r,hk,ha,hb',mem_some.mp hu,mem_some.mp hv,
          hq,hr,hs,by omega⟩)
      · obtain ⟨q,hq,he,_⟩ := away p hp hit
        exact .inl ⟨k,x,y,q,hk,.inr ⟨mem_some.mp hu,mem_some.mp hv⟩,
          fun e => huv (congrArg some e),hq,by omega⟩

end Erdos64
