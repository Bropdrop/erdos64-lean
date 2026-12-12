module

public import Mathlib.GroupTheory.Solvable
public import Mathlib.GroupTheory.SpecificGroups.Cyclic
public import Mathlib.GroupTheory.GroupAction.Primitive

/-!
# Solvable permutation groups of prime degree

The last nontrivial term of the derived series is abelian and normal.
Primitivity makes it transitive, hence regular by faithfulness. Its orbit
coordinates identify the points with the additive group of the prime field.
Normality then makes every permutation in the group affine.
-/

@[expose] public section

namespace Erdos64.SolvablePrime

open MulAction

/-- Choose the last nontrivial derived subgroup. -/
private theorem abelian_normal (G : Type*) [Group G] [Group.IsSolvable G]
    (h : (⊤ : Subgroup G) ≠ ⊥) :
    ∃ N : Subgroup G, N.Normal ∧ N ≠ ⊥ ∧ IsMulCommutative N := by
  obtain ⟨n, hn⟩ := Group.IsSolvable.solvable (G := G)
  induction n with
  | zero => exact False.elim (h hn)
  | succ n ih =>
    by_cases he : derivedSeries G n = ⊥
    · exact ih he
    · exact ⟨_, derivedSeries_normal G n, he, Subgroup.commutator_self_eq_bot_iff.mp hn⟩

/-- A faithful, transitive, abelian action is regular. -/
theorem regular {N S : Type*} [Group N] [IsMulCommutative N]
    [MulAction N S] [FaithfulSMul N S] [IsPretransitive N S] (z : S) :
    Function.Bijective (fun n : N => n • z) := by
  refine ⟨?_, fun y => exists_smul_eq N z y⟩
  intro a b hab
  change a • z = b • z at hab
  apply eq_of_smul_eq_smul (α := S)
  intro x
  obtain ⟨c, rfl⟩ := exists_smul_eq N z x
  rw [← mul_smul, mul_comm' a c, mul_smul, hab, ← mul_smul, mul_comm' c b, mul_smul]

/-- A permutation of the prime field with constant first difference is affine. -/
private theorem affine_of_step {p : ℕ} [Fact p.Prime] (f : ZMod p → ZMod p)
    (hf : Function.Injective f) (A : ZMod p) (h : ∀ x, f (1 + x) = A + f x) :
    A ≠ 0 ∧ ∀ x, f x = A * x + f 0 := by
  constructor
  · intro ha
    exact one_ne_zero (hf (by simpa [ha] using h 0))
  intro x
  obtain ⟨n, rfl⟩ := ZMod.natCast_zmod_surjective x
  induction n with
  | zero => simp
  | succ n ih => rw [Nat.cast_succ, add_comm _ 1, h, ih, mul_add, mul_one, add_assoc]

/-- A transitive solvable permutation group of prime degree has a single
labeling in which every element is affine with nonzero multiplier. -/
theorem exists_affine {S : Type*} [Finite S] (p : ℕ) [hp : Fact p.Prime]
    (hc : Nat.card S = p) (G : Subgroup (Equiv.Perm S)) [Group.IsSolvable G]
    (ht : ∀ x y : S, ∃ g : G, g.val x = y) :
    ∃ e : S ≃ ZMod p, ∀ g ∈ G, ∃ A b : ZMod p, A ≠ 0 ∧ ∀ x, e (g x) = A * e x + b := by
  have hprime : (Nat.card S).Prime := hc.symm ▸ hp.out
  let : Nontrivial S := Finite.one_lt_card_iff_nontrivial.mp hprime.one_lt
  let : IsPretransitive G S := ⟨ht⟩
  let : IsPreprimitive G S := IsPreprimitive.of_prime_card hprime
  obtain ⟨z, w, hzw⟩ := exists_pair_ne S
  have hG : (⊤ : Subgroup G) ≠ ⊥ := by
    obtain ⟨g, hg⟩ := ht z w
    intro he
    have hg1 : g = 1 := Subgroup.mem_bot.mp (he ▸ Subgroup.mem_top g)
    rw [hg1] at hg
    exact hzw hg
  obtain ⟨N, hN, hn, hcomm⟩ := abelian_normal G hG
  have hfix : fixedPoints N S ≠ Set.univ := by
    intro he
    apply hn
    apply eq_bot_iff.mpr
    intro n h
    apply Subgroup.mem_bot.mpr
    apply eq_of_smul_eq_smul (α := S)
    intro x
    rw [one_smul]
    have hx : x ∈ fixedPoints N S := he.symm ▸ Set.mem_univ x
    exact hx ⟨n, h⟩
  let : IsPretransitive N S := IsQuasiPreprimitive.isPretransitive_of_normal hfix
  let orbitMap : N ≃ S := Equiv.ofBijective (fun n : N => n • z) (regular z)
  have hcard : Nat.card N = p := (Nat.card_congr orbitMap).trans hc
  have hcyc := isCyclic_of_prime_card hcard
  let E : ZMod p ≃+ Additive N :=
    zmodAddEquivOfGenerator (isAddCyclic_additive_iff.mpr hcyc).exists_generator.choose_spec hcard
  let φ := E.toEquiv.trans (Additive.toMul.trans orbitMap)
  have hadd (x y : ZMod p) : φ (x + y) = (E x).toMul.val • φ y := by
    change (E (x + y)).toMul • z = (E x).toMul • (E y).toMul • z
    rw [map_add, toMul_add, mul_smul]
  refine ⟨φ.symm, ?_⟩
  intro g hg
  let u : G := ⟨g, hg⟩
  let τ := (E 1).toMul
  obtain ⟨A, ha⟩ := (E.toEquiv.trans Additive.toMul).surjective
    ⟨u * τ.val * u⁻¹, hN.conj_mem _ τ.property u⟩
  have hconj : (E A).toMul.val = u * τ.val * u⁻¹ := congrArg Subtype.val ha
  let f := fun x => φ.symm (g (φ x))
  have hinj : Function.Injective f := φ.symm.injective.comp (g.injective.comp φ.injective)
  have hstep (x : ZMod p) : f (1 + x) = A + f x := by
    apply φ.injective
    rw [hadd A]
    simp only [f, Equiv.apply_symm_apply, hadd]
    change u • (τ.val • φ x) = (E A).toMul.val • (u • φ x)
    rw [hconj, mul_smul, inv_smul_smul, mul_smul]
  obtain ⟨ha0, hf⟩ := affine_of_step f hinj A hstep
  refine ⟨A, f 0, ha0, ?_⟩
  intro x
  simpa only [f, Equiv.apply_symm_apply] using hf (φ.symm x)

end Erdos64.SolvablePrime
