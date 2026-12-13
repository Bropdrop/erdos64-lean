module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Finset.Max

/-!
# An edge identity for four terminal paths

Take the first vertex with two earlier neighbors and its greatest
earlier neighbor. This edge supports a switch between four paths.
The two auxiliary routes can be separated using only the order.
-/

@[expose] public section
namespace Erdos64
namespace TerminalIdentity
open Finset SimpleGraph

variable {V : Type} [LinearOrder V] [Fintype V] {G : SimpleGraph V} {s t : V}

private theorem interior (size : 3 ≤ Fintype.card V) (first : ∀ x, s ≤ x)
    (last : ∀ x, x ≤ t) : ∃ x, s < x ∧ x < t := by
  by_contra! h
  have sub : (univ : Finset V) ⊆ {s, t} := by
    intro x _
    rcases (first x).eq_or_lt with e | l
    · exact mem_insert.mpr (.inl e.symm)
    · exact mem_insert.mpr (.inr (mem_singleton.mpr (le_antisymm (last x) (h x l))))
  have small := (card_le_card sub).trans card_le_two
  rw [card_univ] at small
  omega

private theorem third [DecidableRel G.Adj] {x : V} (deg : 3 ≤ G.degree x) (a b : V) :
    ∃ z, G.Adj x z ∧ z ≠ a ∧ z ≠ b := by
  by_contra! none
  have sub : G.neighborFinset x ⊆ {a, b} := by
    intro z hz
    by_cases e : z = a
    · exact mem_insert.mpr (.inl e)
    · exact mem_insert.mpr (.inr (mem_singleton.mpr (none z ((G.mem_neighborFinset _ _).mp hz) e)))
  have small := (card_le_card sub).trans card_le_two
  rw [card_neighborFinset_eq_degree] at small
  omega

/-- Pick the first merge v and the greatest predecessor u of v.
An earlier incoming neighbor w of v and a different outgoing
neighbor z of u supply the two alternate routes. -/
private theorem switch_edge [DecidableRel G.Adj]
    (size : 3 ≤ Fintype.card V) (first : ∀ x, s ≤ x) (last : ∀ x, x ≤ t)
    (earlier : ∀ x, s < x → x < t → ∃ y, y < x ∧ G.Adj y x)
    (deg : ∀ x, s < x → x < t → 3 ≤ G.degree x) :
    ∃ u v w z, w < u ∧ u < v ∧ u < z ∧ z ≠ v ∧
      G.Adj u v ∧ G.Adj w v ∧ G.Adj u z ∧
      ∀ y, y < v → G.Adj y v → y ≤ u := by
  classical
  let merge (v : V) := ∃ a b, a < v ∧ b < v ∧ G.Adj a v ∧ G.Adj b v ∧ a ≠ b
  let M := univ.filter merge
  have nonempty : M.Nonempty := by
    obtain ⟨k, sk, kt⟩ := interior size first last
    let I := univ.filter fun x => s < x ∧ x < t
    obtain ⟨m, hm, greatest⟩ := I.exists_max_image id
      ⟨k, mem_filter.mpr ⟨mem_univ _, sk, kt⟩⟩
    obtain ⟨sm, mt⟩ := (mem_filter.mp hm).2
    obtain ⟨a, am, adj⟩ := earlier m sm mt
    obtain ⟨b, mb, ba, bt⟩ := third (deg m sm mt) a t
    have bm : b < m := by
      rcases mb.ne.lt_or_gt with l | l
      · have h : b ≤ m := greatest b (mem_filter.mpr
          ⟨mem_univ _, sm.trans l, lt_of_le_of_ne (last b) bt⟩)
        exact (not_lt.mpr h l).elim
      · exact l
    exact ⟨m, mem_filter.mpr ⟨mem_univ _, a, b, am, bm, adj, mb.symm, ba.symm⟩⟩
  obtain ⟨v, hv, least⟩ := M.exists_min_image id nonempty
  obtain ⟨a, b, av, bv, ha, hb, ab⟩ := (mem_filter.mp hv).2
  let L := univ.filter fun y => y < v ∧ G.Adj y v
  obtain ⟨u, hu, largest⟩ := L.exists_max_image id
    ⟨a, mem_filter.mpr ⟨mem_univ _, av, ha⟩⟩
  obtain ⟨uv, edge⟩ := (mem_filter.mp hu).2
  have bound (y : V) (yv : y < v) (h : G.Adj y v) : y ≤ u :=
    largest y (mem_filter.mpr ⟨mem_univ _, yv, h⟩)
  obtain ⟨w, wu, wv⟩ : ∃ w, w < u ∧ G.Adj w v := by
    rcases (bound a av ha).lt_or_eq with lt | eq
    · exact ⟨a, lt, ha⟩
    · exact ⟨b, lt_of_le_of_ne (bound b bv hb) (eq ▸ ab.symm), hb⟩
  have su := (first w).trans_lt wu
  have ut := uv.trans_le (last v)
  obtain ⟨p, pu, hp⟩ := earlier u su ut
  obtain ⟨z, uz, zp, zv⟩ := third (deg u su ut) p v
  have lt : u < z := by
    rcases uz.ne.lt_or_gt with l | l
    · exact l
    · have bad : v ≤ u := least u (mem_filter.mpr
        ⟨mem_univ _, p, z, pu, l, hp, uz.symm, zp.symm⟩)
      exact (not_lt.mpr bad uv).elim
  exact ⟨u, v, w, z, wu, uv, lt, zv, edge, wv, uz, bound⟩

/-- Any vertex before t can be reached with all vertices at or below it. -/
private theorem lower_path (first : ∀ x, s ≤ x)
    (earlier : ∀ x, s < x → x < t → ∃ y, y < x ∧ G.Adj y x)
    (x : V) (xt : x < t) : ∃ p : G.Walk s x, p.IsPath ∧ ∀ y ∈ p.support, y ≤ x := by
  classical
  let good (a : V) := ∃ p : G.Walk s a, p.IsPath ∧ ∀ y ∈ p.support, y ≤ a
  let bad := univ.filter fun a => a < t ∧ ¬good a
  by_contra none
  obtain ⟨a, ha, least⟩ := bad.exists_min_image id
    ⟨x, mem_filter.mpr ⟨mem_univ _, xt, none⟩⟩
  obtain ⟨at', fail⟩ := (mem_filter.mp ha).2
  apply fail
  rcases (first a).eq_or_lt with rfl | sa
  · exact ⟨.nil, .nil, by simp⟩
  obtain ⟨b, ba, edge⟩ := earlier a sa at'
  have g : good b := by
    by_contra h
    have l : a ≤ b := least b (mem_filter.mpr ⟨mem_univ _, ba.trans at', h⟩)
    exact not_lt.mpr l ba
  obtain ⟨p, hp, low⟩ := g
  refine ⟨p.concat edge, hp.concat (fun h => not_lt.mpr (low _ h) ba) _, ?_⟩
  intro y hy
  simp only [Walk.support_concat, List.mem_append, List.mem_singleton] at hy
  rcases hy with h | rfl
  · exact (low _ h).trans ba.le
  · exact le_rfl

/-- Starting above u, one can use increasing edges up to t while
missing any specified v with no incoming neighbor above u. -/
private theorem upper_path {u v : V} (last : ∀ x, x ≤ t) (su : s ≤ u)
    (later : ∀ x, s < x → x < t → ∃ y, x < y ∧ G.Adj x y)
    (bound : ∀ y, y < v → G.Adj y v → y ≤ u)
    (x : V) (ux : u < x) :
    ∃ p : G.Walk x t, p.IsPath ∧ ∀ y ∈ p.support, x ≤ y ∧ (x ≠ v → y ≠ v) := by
  classical
  let good (a : V) := ∃ p : G.Walk a t, p.IsPath ∧
    ∀ y ∈ p.support, a ≤ y ∧ (a ≠ v → y ≠ v)
  let bad := univ.filter fun a => u < a ∧ ¬good a
  by_contra none
  obtain ⟨a, ha, largest⟩ := bad.exists_max_image id
    ⟨x, mem_filter.mpr ⟨mem_univ _, ux, none⟩⟩
  obtain ⟨ua, fail⟩ := (mem_filter.mp ha).2
  apply fail
  rcases (last a).eq_or_lt with rfl | at'
  · exact ⟨.nil, .nil, by simp⟩
  obtain ⟨b, ab, edge⟩ := later a (su.trans_lt ua) at'
  have bv : b ≠ v := by
    rintro rfl
    exact not_lt.mpr (bound _ ab edge) ua
  have g : good b := by
    by_contra h
    have l : b ≤ a := largest b (mem_filter.mpr ⟨mem_univ _, ua.trans ab, h⟩)
    exact not_lt.mpr l ab
  obtain ⟨p, hp, high⟩ := g
  refine ⟨.cons edge p, hp.cons (fun h => not_lt.mpr (high _ h).1 ab), ?_⟩
  intro y hy
  rcases List.mem_cons.mp hy with rfl | h
  · exact ⟨le_rfl, id⟩
  · exact ⟨ab.le.trans (high _ h).1, fun _ => (high _ h).2 bv⟩


omit [LinearOrder V] [Fintype V] in
private theorem bridge {u v : V} {p : G.Walk s u} {q : G.Walk v t}
    (edge : G.Adj u v) (hp : p.IsPath) (hq : q.IsPath)
    (disj : ∀ x ∈ p.support, x ∉ q.support) :
    (p.append (.cons edge q)).IsPath := by
  rw [Walk.isPath_def, Walk.support_append, Walk.support_cons, List.tail_cons, List.nodup_append']
  exact ⟨hp.support_nodup, hq.support_nodup, List.disjoint_left.mpr fun {_} h => disj _ h⟩

end TerminalIdentity

open TerminalIdentity SimpleGraph in
/-- Four simple paths from the least to the greatest vertex with
an exact identity of unoriented edge weights. The same paths and
the same edge work simultaneously for every weighting. -/
theorem terminal_identity {V : Type} [LinearOrder V] [Fintype V]
    (G : SimpleGraph V) [DecidableRel G.Adj] (s t : V)
    (size : 3 ≤ Fintype.card V) (first : ∀ x, s ≤ x) (last : ∀ x, x ≤ t)
    (earlier : ∀ x, s < x → x < t → ∃ y, y < x ∧ G.Adj y x)
    (later : ∀ x, s < x → x < t → ∃ y, x < y ∧ G.Adj x y)
    (deg : ∀ x, s < x → x < t → 3 ≤ G.degree x) :
    ∃ (u v : V) (A B C D : G.Walk s t),
      u < v ∧ G.Adj u v ∧ A.IsPath ∧ B.IsPath ∧ C.IsPath ∧ D.IsPath ∧
      A.length + D.length = B.length + C.length + 2 ∧
      ∀ (M : Type) [AddCommMonoid M] (f : Sym2 V → M),
        (A.edges.map f).sum + (D.edges.map f).sum =
          (B.edges.map f).sum + (C.edges.map f).sum + f s(u,v) + f s(u,v) := by
  obtain ⟨u, v, w, z, wu, uv, uz, zv, edge, wv, out, bound⟩ :=
    switch_edge size first last earlier deg
  obtain ⟨P, hp, p⟩ := lower_path first earlier u (uv.trans_le (last v))
  obtain ⟨L, hl, l⟩ := lower_path first earlier w ((wu.trans uv).trans_le (last v))
  obtain ⟨Q, hq, q⟩ := upper_path last (first u) later bound v uv
  obtain ⟨T, ht, h⟩ := upper_path last (first u) later bound z uz
  -- The paths R and S have disjoint supports. R is below u except
  -- for its last vertex v, while S is at or above u and misses v.
  let R := L.concat wv
  let S := Walk.cons out T
  have hr : R.IsPath := hl.concat (fun m => not_lt.mpr (l _ m) (wu.trans uv)) wv
  have hs : S.IsPath := ht.cons (fun m => not_lt.mpr (h _ m).1 uz)
  have separate (x : V) (xr : x ∈ R.support) (xs : x ∈ S.support) : False := by
    simp only [R, Walk.support_concat, List.mem_append, List.mem_singleton] at xr
    simp only [S, Walk.support_cons, List.mem_cons] at xs
    rcases xr with left | rfl <;> rcases xs with eq | right
    · subst x
      exact not_lt.mpr (l _ left) wu
    · exact not_lt.mpr ((h _ right).1.trans (l _ left)) (wu.trans uz)
    · exact uv.ne eq.symm
    · exact (h _ right).2 zv rfl
  refine ⟨u, v, P.append (.cons edge Q), L.append (.cons wv Q),
    P.append (.cons out T), R.append (.cons edge.symm S),
    uv, edge, bridge edge hp hq ?_, bridge wv hl hq ?_, bridge out hp ht ?_,
    bridge edge.symm hr hs separate, ?_, ?_⟩
  · exact fun x hx hy => not_lt.mpr ((q _ hy).1.trans (p _ hx)) uv
  · exact fun x hx hy => not_lt.mpr ((q _ hy).1.trans (l _ hx)) (wu.trans uv)
  · exact fun x hx hy => not_lt.mpr ((h _ hy).1.trans (p _ hx)) uz
  · simp only [R, S, Walk.length_append, Walk.length_cons, Walk.length_concat]
    omega
  · intro M inst f
    simp only [R, S, Walk.edges_append, Walk.edges_cons, Walk.edges_concat,
      List.concat_eq_append, List.map_append, List.map_cons, List.map_nil, List.sum_append,
      List.sum_cons, List.sum_nil, add_zero]
    rw [show s(v,u) = s(u,v) from Sym2.eq_swap]
    ac_rfl

end Erdos64
