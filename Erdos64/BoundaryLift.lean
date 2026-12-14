module

public import Erdos64.TerminalCut
import Mathlib.Combinatorics.SimpleGraph.DeleteEdges
import CycleTransfer

/-!
# Sparsity of a boundary joined by uniform dyadic paths

A simple cycle of the boundary uses each unoriented edge at most once.
Replacing those edges by disjoint paths of length 2^t therefore gives
a simple cycle with the length multiplied by 2^t. Under one-deficit
minimality, every nonempty smaller boundary and every nonempty induced
subgraph of it must have at least two units of degree deficit.
-/

@[expose] public section

namespace Erdos64
open SimpleGraph

variable {V W : Type}

/-- Transfer dyadic cycle exclusion to an arbitrary simple graph realized
by uniform dyadic paths. The two orientations of a given edge need not
be realized by reversals of the same path. -/
theorem boundary_lift (H : SimpleGraph V) (G : SimpleGraph W)
    (f : V → W) (inj : Function.Injective f) (t : ℕ)
    (p : ∀ x y : V, H.Adj x y → G.Walk (f x) (f y))
    (paths : ∀ x y (h : H.Adj x y), (p x y h).IsPath ∧ (p x y h).length = 2 ^ t)
    (away : ∀ x y (h : H.Adj x y) j, 0 < j → j < 2 ^ t → ∀ z, (p x y h).getVert j ≠ f z)
    (sep : ∀ x y u v (h : H.Adj x y) (k : H.Adj u v), s(x,y) ≠ s(u,v) →
      ∀ i j, 0 < i → i < 2 ^ t → 0 < j → j < 2 ^ t →
        (p x y h).getVert i ≠ (p u v k).getVert j)
    (free : ¬ HasDyadicCycle G) : ¬ HasDyadicCycle H := by
  rintro ⟨e, x, q, he, hq, lq⟩
  let C := CycleSequence.ofWalk q hq
  let path (i : ℕ) (hi : i < q.length) := p _ _ (C.adjacent i hi)
  let point (i j : ℕ) := if hi : i < q.length then (path i hi).getVert j else f (C.vertex i)
  have val (i j : ℕ) (hi : i < q.length) : point i j = (path i hi).getVert j := dite_eq_left hi
  have len (i : ℕ) (hi : i < q.length) : (path i hi).length = 2 ^ t :=
    (paths _ _ (C.adjacent i hi)).2
  let R : UniformPathRing G.Adj q.length (2 ^ t) := {
    length_pos := Nat.pow_pos (by decide)
    branch := fun i => f (C.vertex i)
    branch_injective := fun hi hj eq => C.vertex_injective hi hj (inj eq)
    path := point
    start := by
      intro i hi
      rw [val _ _ hi, Walk.getVert_zero]
    finish := by
      intro i hi
      rw [val _ _ hi, ← len i hi, Walk.getVert_length]
    adjacent := by
      intro i hi j hj
      rw [val _ _ hi, val _ _ hi]
      exact (path i hi).adj_getVert_succ (by rwa [len i hi])
    path_injective := by
      intro i hi j k hj hk eq
      rw [val _ _ hi, val _ _ hi] at eq
      rw [← len i hi] at hj hk
      exact (paths _ _ (C.adjacent i hi)).1.getVert_injOn hj hk eq
    interior_avoids_branch := by
      intro i hi j hj lj k _
      rw [val _ _ hi]
      exact away _ _ (C.adjacent i hi) j hj lj _
    interiors_disjoint := by
      intro i hi k hk ne j hj lj u hu lu
      rw [val _ _ hi, val _ _ hk]
      exact sep _ _ _ _ (C.adjacent i hi) (C.adjacent k hk)
        (fun eq => ne (C.edge_index_unique hi hk (Sym2.eq_iff.mp eq))) j u hj lj hu lu
  }
  have big := C.length_ge.trans (Nat.le_mul_of_pos_right _ R.length_pos)
  obtain ⟨y, c, hc, lc⟩ := R.exists_dyadicCycle (b := t) big lq rfl
  exact free ⟨e + t, y, c, by omega, hc, lc⟩

/-- A nonempty dyadic-free boundary below the comparison order has
at least two units of deficit from degree three. -/
theorem boundary_deficit [Fintype V] [Nonempty V] (H : SimpleGraph V)
    [DecidableRel H.Adj] (N : ℕ) (small : OneDeficitBound N)
    (lt : Fintype.card V < N) (free : ¬ HasDyadicCycle H) :
    2 ≤ degreeDeficit H := by
  by_contra! bad
  exact free (small V H lt (by omega))

private theorem peel (N : ℕ) (small : OneDeficitBound N) (n : ℕ) :
    ∀ (U : Type) [Fintype U] (H : SimpleGraph U) [DecidableRel H.Adj],
      Fintype.card U = n → n < N → ¬ HasDyadicCycle H → H.edgeFinset.card ≤ 2 * n - 3 := by
  induction n with
  | zero =>
    intro U _ H _ hn _ _
    simpa [hn] using (card_edgeFinset_le_card_choose_two (G := H))
  | succ n ih =>
    intro U _ H _ hn lt free
    classical
    have : Nonempty U := Fintype.card_pos_iff.mp (by omega)
    obtain ⟨v, hv⟩ : ∃ v, H.degree v ≤ 2 := by
      by_contra! h
      have zero : degreeDeficit H = 0 := Finset.sum_eq_zero fun x _ =>
        Nat.sub_eq_zero_of_le (h x)
      have := boundary_deficit H N small (by omega) free
      omega
    let S := ({v} : Set U)ᶜ
    let f := Embedding.induce (G := H) S
    have nf : ¬ HasDyadicCycle (H.induce S) := by
      rintro ⟨k, x, p, hk, hp, lp⟩
      exact free ⟨k, f.toHom x, p.map f.toHom, hk, hp.map f.injective, by simpa using lp⟩
    have card : Fintype.card S = n := by
      change Fintype.card {w : U // ¬ w = v} = n
      rw [Fintype.card_subtype_compl (fun w : U => w = v), hn]
      simp
    have bound := ih S (H.induce S) card (by omega) nf
    have rem := (H.card_edgeFinset_induce_compl_singleton v).trans
      (H.card_edgeFinset_deleteIncidenceSet v)
    change (H.induce S).edgeFinset.card = H.edgeFinset.card - H.degree v at rem
    have := H.degree_lt_card_verts v
    omega

/-- Peeling a vertex of degree at most two from each induced subgraph
bounds the number of boundary edges. Subtraction truncates for order 0 or 1. -/
theorem boundary_edges [Fintype V] (H : SimpleGraph V)
    [DecidableRel H.Adj] (N : ℕ) (small : OneDeficitBound N)
    (lt : Fintype.card V < N) (free : ¬ HasDyadicCycle H) :
    H.edgeFinset.card ≤ 2 * Fintype.card V - 3 :=
  peel N small _ V H rfl lt free

end Erdos64
