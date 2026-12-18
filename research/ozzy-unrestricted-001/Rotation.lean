import Mathlib.Combinatorics.SimpleGraph.Bipartite
import Mathlib.Combinatorics.SimpleGraph.Paths

/-! Rotation at a chord, and the surplus obstruction for the graph of
changing edges. The extraction of this graph from the path family
is the written argument in ROTATION.md. -/

namespace OzzyRotation
open SimpleGraph Finset
variable {V : Type*} {G : SimpleGraph V} {x p f e : V}

/-- Swapping p-f for p-e and reversing the suffix preserves all vertices. -/
theorem pivot (a : G.Walk x p) (b : G.Walk f e)
    (pf : G.Adj p f) (pe : G.Adj p e)
    (path : (a.append (.cons pf b)).IsPath) :
    ∃ r : G.Walk x f, r.IsPath ∧ r.length = (a.append (.cons pf b)).length ∧
      r.support.Perm (a.append (.cons pf b)).support := by
  let r := a.append (.cons pe b.reverse)
  have eq : r.support.Perm (a.append (.cons pf b)).support := by
    simp only [r, Walk.support_append, Walk.support_cons, List.tail_cons, Walk.support_reverse]
    exact List.Perm.append_left _ (List.reverse_perm _)
  refine ⟨r, (Walk.isPath_def r).mpr (eq.nodup_iff.mpr path.support_nodup), ?_, eq⟩
  simp [r]

private lemma propagate {S : V → Prop} {u v : V} (step : ∀ a b, G.Adj a b → S a → S b)
    (q : G.Walk u v) (start : S u) : S v := by
  induction q with
  | nil => exact start
  | cons h _ ih => exact ih (step _ _ h start)

variable [Fintype V] [DecidableEq V] [DecidableRel G.Adj]
  {M : SimpleGraph V} [DecidableRel M.Adj] {E : Finset V}

omit [Fintype V] [DecidableEq V] [DecidableRel G.Adj] in
/-- In the hypothetical two-regular case every two-step turn from E
returns to E. An interior edge in E then propagates to the whole graph. -/
theorem independent (conn : G.Connected) (miss : ∃ r, r ∉ E)
    (turn : ∀ u v w, u ∈ E → G.Adj u v → G.Adj v w → w ∈ E)
    {u v : V} (uv : G.Adj u v) (hu : u ∈ E) (hv : v ∈ E) : False := by
  let S := fun a => a ∈ E ∧ ∃ b ∈ E, G.Adj b a
  have step : ∀ a b, G.Adj a b → S a → S b := by
    rintro a b h ⟨ha,c,hc,ca⟩
    exact ⟨turn c a b hc ca h, a, ha, h⟩
  obtain ⟨r,hr⟩ := miss
  obtain ⟨q⟩ := conn.preconnected v r
  exact hr (propagate step q ⟨hv,u,hu,uv⟩).1

/-- A regular bipartite graph of degree two cannot admit a spanning
matching with exactly one exposed vertex. The matching is given as M. -/
theorem parity (cross : G.IsBipartiteWith ↑E ↑(Eᶜ : Finset V))
    (reg : ∀ v, G.degree v = 2) (seed : e ∈ E) (sub : M ≤ G)
    (matching : ∀ v, M.degree v = if v = e then 0 else 1) : False := by
  have cross' : M.IsBipartiteWith ↑E ↑(Eᶜ : Finset V) :=
    ⟨cross.disjoint, fun _ _ h => cross.mem_of_adj (sub h)⟩
  have a := isBipartiteWith_sum_degrees_eq cross
  simp [reg] at a
  have b := isBipartiteWith_sum_degrees_eq cross'
  have right : ∑ v ∈ Eᶜ, M.degree v = (Eᶜ : Finset V).card := by
    calc
      _ = ∑ _ ∈ Eᶜ, 1 := sum_congr rfl fun v hv => by
        have ne : v ≠ e := fun h => (mem_compl.mp hv) (h.symm ▸ seed)
        simp [matching, ne]
      _ = _ := by simp
  have left : ∑ v ∈ E, M.degree v < E.card := by
    calc
      _ < ∑ _ ∈ E, 1 := sum_lt_sum (fun v _ => by rw [matching]; split <;> decide)
        ⟨e,seed,by simp [matching]⟩
      _ = _ := by simp
  omega

/-- The changing-edge graph has at least two independent cycles.
The matching and turn assumptions are needed only if all degrees are two. -/
theorem surplus (conn : G.Connected) (low : ∀ v, 2 ≤ G.degree v)
    (seed : e ∈ E) (miss : ∃ r, r ∉ E)
    (cover : ∀ u v, G.Adj u v → u ∈ E ∨ v ∈ E)
    (sub : M ≤ G)
    (turn : (∀ v, G.degree v = 2) → ∀ u v w, u ∈ E → G.Adj u v → G.Adj v w → w ∈ E)
    (matching : (∀ v, G.degree v = 2) → ∀ v, M.degree v = if v = e then 0 else 1) :
    Fintype.card V + 1 ≤ G.edgeFinset.card := by
  have strict : ∃ v, 2 < G.degree v := by
    by_contra! small
    have reg v := (low v).antisymm' (small v)
    have cross : G.IsBipartiteWith ↑E ↑(Eᶜ : Finset V) := by
      constructor
      · exact Set.disjoint_left.mpr fun _ ha hb => mem_compl.mp hb ha
      · intro u v uv
        have h := independent conn miss (turn reg) uv
        rcases cover u v uv with hu | hv
        · exact .inl ⟨hu,mem_compl.mpr (h hu)⟩
        · exact .inr ⟨mem_compl.mpr (fun hu => h hu hv),hv⟩
    exact parity cross reg seed sub (matching reg)
  obtain ⟨v,hv⟩ := strict
  have lt : (∑ _ : V, 2 : ℕ) < ∑ u, G.degree u :=
    sum_lt_sum (fun u _ => low u) ⟨v,mem_univ v,hv⟩
  rw [sum_degrees_eq_twice_card_edges] at lt
  simp only [sum_const, card_univ, smul_eq_mul] at lt
  omega

end OzzyRotation
