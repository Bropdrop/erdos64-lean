module

public import Erdos64.SimultaneousCuts
public import Erdos64.PairIdentification

@[expose] public section

/-!
Global contraction invariants. The public statement uses only original
graph walks, undirected edge sets, cut indicators, and natural numbers.
-/
namespace Erdos64

variable {V : Type} {G : SimpleGraph V}

/-- Edges of the walk crossing a specified cut. -/
noncomputable def cutEdges (b : V → Bool) {u v : V} (p : G.Walk u v) : Finset (Sym2 V) := by
  classical
  exact p.edges.toFinset.filter (fun e => ∃ x y, s(x, y) = e ∧ b x ≠ b y)

private theorem cut_eq {b : V → Bool} {f : V → V} {u v : V} (p : G.Walk u v)
    (hf : Function.Involutive f) (hc : ∀ x y, G.Adj x y → (f x = y ↔ b x ≠ b y)) :
    cutEdges b p = matchedEdges f p := by
  classical
  ext e
  induction e using Sym2.inductionOn with
  | _ x y =>
    rw [mem_matchedEdges_iff p hf, cutEdges, Finset.mem_filter, List.mem_toFinset]
    refine and_congr_right fun he => ?_
    rw [hc x y (p.adj_of_mem_edges he)]
    constructor
    · rintro ⟨a, c, h, hne⟩
      rcases Sym2.eq_iff.mp h with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
      · exact hne
      · exact hne.symm
    · exact fun h => ⟨x,y,rfl,h⟩

variable [Fintype V] [Nonempty V] [DecidableRel G.Adj]

/-- Powers along simple paths, clean cycles through prescribed vertices,
the exact matching obstruction, and distinct simultaneous even witnesses
at every cut-selection size. All assume global order minimality. -/
theorem contraction_invariants (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hmin : CounterexampleOrderMinimal G) :
    (∀ a b : V, a ≠ b → ∃ (k : ℕ) (p : G.Walk a b), 1 ≤ k ∧ p.IsPath ∧ p.length = 2^k) ∧
    (∀ a b : V, a ≠ b → (∀ x, G.Adj a x → G.Adj b x → 4 ≤ G.degree x) →
      ∃ (k : ℕ) (p : G.Walk a b), 2 ≤ k ∧ p.IsPath ∧ p.length = 2^k) ∧
    (∀ v : V, ∃ (k : ℕ) (p : G.Walk v v), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2^k + 2 ∧
      ∀ i, 2 ≤ i → i + 1 < p.length → ¬ G.Adj v (p.getVert i)) ∧
    (∀ f : V → V, AdmissibleMatching G f → ∃ (v : V) (p : G.Walk v v),
      p.IsCycle ∧ 4 ≤ p.length ∧ 0 < dyadicGap p.length ∧
      (matchedEdges f p).card = dyadicGap p.length) ∧
    (∀ (d : ℕ) (side : Fin d → V → Bool),
      (∀ i, ∃ x y, G.Adj x y ∧ side i x ≠ side i y) →
      (∀ i j x y z, G.Adj x y → side i x ≠ side i y →
        G.Adj x z → side j x ≠ side j z → i = j ∧ y = z) →
      ∃ row : Fin d → ℕ × (Fin d → ℕ), Function.Injective row ∧
        ∀ j, ∃ (s : Finset (Fin d)) (v : V) (p : G.Walk v v),
          s.card = j.val + 1 ∧ p.IsCycle ∧ 4 ≤ p.length ∧ Even p.length ∧
          2 ≤ dyadicGap p.length ∧
          row j = (dyadicGap p.length, fun i => (cutEdges (side i) p).card) ∧
          ∑ i ∈ s, (cutEdges (side i) p).card = dyadicGap p.length) := by
  refine ⟨fun _ _ h => hmin.dyadic_path hd hf h,
    fun _ _ h => hmin.dyadic_path_of_common_high hd hf h,
    hmin.clean_cycle_through_add_two hd hf, fun _ M => M.cycle_gap hd hf hmin, ?_⟩
  intro d side hcross hone
  let A : CutFamily G (Fin d) := ⟨side, hcross, hone⟩
  obtain ⟨row, hinj, hrow⟩ := A.representatives hd hf hmin Finset.univ
  have he : d = (Finset.univ : Finset (Fin d)).card := by simp
  refine ⟨fun j => row (Fin.cast he j), fun a b h => Fin.ext (congrArg (fun z : Fin (Finset.univ : Finset (Fin d)).card => z.val) (hinj h)), ?_⟩
  intro j
  obtain ⟨s, _, hs, ⟨_, n, C, _, _, hg, hn, _, hgap, heq⟩, hit⟩ := hrow (Fin.cast he j)
  obtain ⟨v, p, hp, hl, hall⟩ := selectedSteps_all C
  have hc (i : Fin d) : (cutEdges (side i) p).card = selectedSteps (A.mate i) C := by
    have hm := (A.mate_exists i).choose_spec
    rw [cut_eq p hm.1.inv hm.2]
    exact hall _ hm.1.inv
  refine ⟨s,v,p,hs,hp,?_,?_,?_,?_,?_⟩
  · rw [hl]; exact hg.1
  · rw [hl]; exact hn
  · rw [hl]; exact hgap
  · simp_rw [hl, hc]; exact heq
  · rw [heq] at hit
    simp_rw [hl, hc]
    exact hit.2

end Erdos64
