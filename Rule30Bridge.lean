module

public import Rule30RelationalCore
public import GraphCover
public import FiniteModel

@[expose] public section

/-!
# Applying the Rule30 repository's exact relation calculus to graph covers

The Rule30 core's `ClockMonoid.path` theorem is applied to the actual lifted
vertices of an arbitrary permutation cover. Both alphabet symbols carry the
cover adjacency relation, so a length-L word encodes L successive graph edges.
The resulting theorem checks composition and endpoints without any assumption
that edge permutations commute.

The relation calculus records walks. Simplicity and disjoint interiors remain
separate obligations, provided by UniformK4/UniformTheta and the cycle-expansion
proof. No claim about simple cycles is inferred from a relational word alone.
-/

namespace Erdos64

namespace PermutationCover

-- The original Rule30 theorem is stated for Type; that includes all finite
-- graph and sheet types used in the present eight-sheet theorem.
variable {V S : Type} {B : SimpleGraph V}

/-- Forget the alphabet label and retain the actual lifted-graph edge relation. -/
def edgeAlphabet (C : PermutationCover B S) :
    Bool → Rule30Submission.ClockMonoid.Rel (V × S) := fun _ => C.graph.Adj

/-- Reuse of the original Rule30 `path` theorem gives the precise walk meaning
of an arbitrary constant-label word in the graph cover. -/
theorem relation_word_iff_walk (C : PermutationCover B S) (L : Nat)
    (a b : V × S) :
    Rule30Submission.ClockMonoid.word C.edgeAlphabet (List.replicate L false) a b ↔
      ∃ u : Nat → V × S, u 0 = a ∧ u L = b ∧
        ∀ i, i < L → C.graph.Adj (u i) (u (i + 1)) := by
  simpa only [List.length_replicate, edgeAlphabet] using
    (Rule30Submission.ClockMonoid.path C.edgeAlphabet (List.replicate L false) a b)

/-- An actual lifted base path supplies the physical-path witness required by
Rule30's `ClockMonoid.path`, with its exact composed sheet permutation. -/
theorem liftPath_relation_certificate (C : PermutationCover B S)
    (p : Nat → V) (s : S) (L : Nat)
    (hp : ∀ j, j < L → B.Adj (p j) (p (j + 1))) :
    Rule30Submission.ClockMonoid.word C.edgeAlphabet (List.replicate L false)
      (p 0, s) (p L, C.along p L s) := by
  apply (Rule30Submission.ClockMonoid.path C.edgeAlphabet
    (List.replicate L false) (p 0, s) (p L, C.along p L s)).mpr
  refine ⟨C.liftPath p s, rfl, ?_, ?_⟩
  · simp only [List.length_replicate]
    rfl
  · intro j hj
    exact C.liftPath_adj p s j (hp j (by
      simpa only [List.length_replicate] using hj))

/-- The repository's append theorem composes two cover-word certificates with
an explicit intermediate lifted vertex. -/
theorem concatenate_relation_certificates (C : PermutationCover B S)
    (u v : List Bool) {a b c : V × S}
    (hu : Rule30Submission.ClockMonoid.word C.edgeAlphabet u a b)
    (hv : Rule30Submission.ClockMonoid.word C.edgeAlphabet v b c) :
    Rule30Submission.ClockMonoid.word C.edgeAlphabet (u ++ v) a c := by
  rw [Rule30Submission.ClockMonoid.append]
  exact ⟨b, hu, hv⟩

/-- Exact repeated-word composition is inherited from the Rule30 blocks
lemma; it does not replace the separate simple-cycle checks. -/
theorem repeated_word_relation (C : PermutationCover B S) (w : List Bool) (n : Nat) :
    Rule30Submission.ClockMonoid.word C.edgeAlphabet
        (Rule30Submission.ClockMonoid.copies w n) =
      Rule30Submission.ClockMonoid.power
        (Rule30Submission.ClockMonoid.word C.edgeAlphabet w) n :=
  Rule30Submission.ClockMonoid.blocks C.edgeAlphabet w n

/-- Every canonical K4 replacement path satisfies the reused relation theorem
in every arbitrary-sheet permutation cover. -/
theorem uniformK4_relation_certificate (C : PermutationCover B S) {L : Nat}
    (U : UniformK4 B L) (a b : Fin 4) (hab : a < b) (s : S) :
    Rule30Submission.ClockMonoid.word C.edgeAlphabet (List.replicate L false)
      (U.branch a, s) (U.branch b, C.along (U.path a b) L s) := by
  have h := C.liftPath_relation_certificate (U.path a b) s L (U.path_adj a b hab)
  simpa only [U.start a b hab, U.finish a b hab] using h

/-- The same Rule30 relation theorem applies to each of the three theta paths. -/
theorem uniformTheta_relation_certificate (C : PermutationCover B S) {L : Nat}
    (U : UniformTheta B L) (i : Fin 3) (s : S) :
    Rule30Submission.ClockMonoid.word C.edgeAlphabet (List.replicate L false)
      (U.branch 0, s) (U.branch 1, C.along (U.path i) L s) := by
  have h := C.liftPath_relation_certificate (U.path i) s L (U.path_adj i)
  simpa only [U.start i, U.finish i] using h

end PermutationCover

/-- The verified theta in census base0 has an exact Rule30 relation certificate
on each lifted path, for every choice of sheet permutations. -/
theorem base0_rule30_path_certificate {S : Type}
    (C : PermutationCover baseGraph0 S) (i : Fin 3) (s : S) :
    Rule30Submission.ClockMonoid.word C.edgeAlphabet (List.replicate 8 false)
      (base0Theta8.branch 0, s)
      (base0Theta8.branch 1, C.along (base0Theta8.path i) 8 s) :=
  C.uniformTheta_relation_certificate base0Theta8 i s

theorem base1_rule30_path_certificate {S : Type}
    (C : PermutationCover baseGraph1 S) (a b : Fin 4) (hab : a < b) (s : S) :
    Rule30Submission.ClockMonoid.word C.edgeAlphabet (List.replicate 4 false)
      (base1K4.branch a, s)
      (base1K4.branch b, C.along (base1K4.path a b) 4 s) :=
  C.uniformK4_relation_certificate base1K4 a b hab s

theorem base2_rule30_path_certificate {S : Type}
    (C : PermutationCover baseGraph2 S) (a b : Fin 4) (hab : a < b) (s : S) :
    Rule30Submission.ClockMonoid.word C.edgeAlphabet (List.replicate 4 false)
      (base2K4.branch a, s)
      (base2K4.branch b, C.along (base2K4.path a b) 4 s) :=
  C.uniformK4_relation_certificate base2K4 a b hab s

theorem base3_rule30_path_certificate {S : Type}
    (C : PermutationCover baseGraph3 S) (a b : Fin 4) (hab : a < b) (s : S) :
    Rule30Submission.ClockMonoid.word C.edgeAlphabet (List.replicate 4 false)
      (base3K4.branch a, s)
      (base3K4.branch b, C.along (base3K4.path a b) 4 s) :=
  C.uniformK4_relation_certificate base3K4 a b hab s

end Erdos64

#print axioms Erdos64.PermutationCover.liftPath_relation_certificate
#print axioms Erdos64.PermutationCover.concatenate_relation_certificates
#print axioms Erdos64.PermutationCover.repeated_word_relation
#print axioms Erdos64.base0_rule30_path_certificate
#print axioms Erdos64.base1_rule30_path_certificate
#print axioms Erdos64.base2_rule30_path_certificate
#print axioms Erdos64.base3_rule30_path_certificate
