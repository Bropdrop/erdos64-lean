module

public import ThetaLift

@[expose] public section

/-!
# Parallel contracted theta edges produce an actual simple cycle

Two distinct lifted theta paths with the same endpoints form a ring of two
internally disjoint paths.  The general expansion theorem admits such a ring
and proves simplicity of the expanded cycle, including at the two junctions.
-/

namespace Erdos64.UniformTheta

variable {V : Type} {B : SimpleGraph V} {L d : Nat}

/-- Follow the first path forward and the second path backward. -/
def parallelRing (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (i j : Fin 3) (s : Fin d) (hij : i ≠ j)
    (hcol : U.labels C i s = U.labels C j s) :
    UniformPathRing C.graph.Adj 2 L := by
  let left : Fin 2 × Fin d := (0, s)
  let right : Fin 2 × Fin d := (1, U.labels C i s)
  let vertex : Nat → Fin 2 × Fin d := fun n => if n = 0 then left else right
  let edge : Nat → Fin 3 := fun n => if n = 0 then i else j
  refine {
    length_pos := U.length_pos
    branch := fun n => U.embed (vertex n)
    branch_injective := ?_
    path := fun n t => U.edgePath C (edge n) (vertex n) t
    start := ?_
    finish := ?_
    adjacent := ?_
    path_injective := ?_
    interior_avoids_branch := ?_
    interiors_disjoint := ?_
  }
  · intro a b ha hb h
    have hab := U.embed_injective h
    interval_cases a <;> interval_cases b <;> simp_all [vertex, left, right]
  · intro n hn
    exact U.edgePath_start C (edge n) (vertex n)
  · intro n hn
    rw [U.edgePath_finish]
    interval_cases n <;> simp [vertex, edge, left, right, ThetaCover.step, hcol]
  · intro n hn t ht
    exact U.edgePath_adj C (edge n) (vertex n) t ht
  · intro n hn t u ht hu heq
    exact U.edgePath_injective C (edge n) (vertex n) ht hu heq
  · intro n hn t ht0 ht m hm
    exact U.edgePath_avoids C (edge n) (vertex n) (vertex m) ht0 ht
  · intro n hn m hm hnm t ht0 ht u hu0 hu heq
    have he := (U.interior_endpoints C (edge n) (edge m) (vertex n) (vertex m)
      ht0 ht hu0 hu heq).1
    interval_cases n <;> interval_cases m <;> simp_all [edge]

/-- The collision case requires no external finite-graph theorem. -/
theorem parallel_hasCycle (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (i j : Fin 3) (s : Fin d) (hij : i ≠ j)
    (hcol : U.labels C i s = U.labels C j s) (hsize : 3 ≤ 2 * L) :
    ∃ (v : V × Fin d) (p : C.graph.Walk v v), p.IsCycle ∧ p.length = 2 * L :=
  (U.parallelRing C i j s hij hcol).exists_isCycle hsize

/-- Failure of separation is exactly the parallel-path case. -/
theorem cycle_of_not_separated (U : UniformTheta B L)
    (C : PermutationCover B (Fin d)) (h : ¬ ThetaCover.Separated (U.labels C))
    (hsize : 3 ≤ 2 * L) :
    ∃ (v : V × Fin d) (p : C.graph.Walk v v), p.IsCycle ∧ p.length = 2 * L := by
  obtain ⟨s, i, j, hij, hcol⟩ := ThetaCover.collision_of_not_separated (U.labels C) h
  exact U.parallel_hasCycle C i j s hij hcol hsize

end Erdos64.UniformTheta
