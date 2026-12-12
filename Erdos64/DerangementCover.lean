module

public import Erdos64.PrimeCover
public import Erdos64.SignedCover

/-!
# Covers with commuting derangements

Only fixed-point-free elements of the monodromy are required to commute.
Burnside's counting lemma shows that these elements generate a transitive
subgroup. If the cover has no simple square, the three non-star generators
map to the same element of order at most two modulo this subgroup. Regular
orbit coordinates then reduce to signed translations.
-/

@[expose] public section

namespace Erdos64

open MulAction

namespace DerangementAction

universe u v

variable {G : Type u} {S : Type v} [Group G] [MulAction G S]

/-- For a finite transitive action, any subgroup containing every
derangement is transitive. Compare Burnside sums on the subgroup and
the whole group. Every term outside the subgroup contributes at least one. -/
theorem transitive [Finite G] [Finite S] [IsPretransitive G S]
    (N : Subgroup G) (hd : ∀ g : G, (∀ x : S, g • x ≠ x) → g ∈ N) :
    IsPretransitive N S := by
  classical
  let := Fintype.ofFinite G
  let := Fintype.ofFinite S
  let m (g : G) := Fintype.card (fixedBy S g)
  have hG : (∑ g, m g) ≤ Fintype.card G := by
    rw [show (∑ g, m g) = _ from sum_card_fixedBy_eq_card_orbits_mul_card_group G S]
    exact (Nat.mul_le_mul_right _ (Fintype.card_le_one_iff_subsingleton.mpr
      ((pretransitive_iff_subsingleton_quotient G S).mp inferInstance))).trans (one_mul _).le
  have hN : (∑ n : N, m n.val) = Fintype.card (orbitRel.Quotient N S) * Fintype.card N :=
    sum_card_fixedBy_eq_card_orbits_mul_card_group N S
  have hout : (∑ _g : {g : G // g ∉ N}, 1) ≤ ∑ g : {g : G // g ∉ N}, m g.val := by
    apply Finset.sum_le_sum
    intro g _
    obtain ⟨x, hx⟩ := not_forall.mp (mt (hd g.val) g.property)
    exact Fintype.card_pos_iff.mpr ⟨⟨x, not_not.mp hx⟩⟩
  have hm := Fintype.sum_subtype_add_sum_subtype (· ∈ N) m
  have hone := Fintype.sum_subtype_add_sum_subtype (· ∈ N) (fun _ => (1 : ℕ))
  apply (pretransitive_iff_subsingleton_quotient N S).mpr
  apply Fintype.card_le_one_iff_subsingleton.mp
  apply Nat.le_of_mul_le_mul_right _ (Fintype.card_pos (α := N))
  rw [← hN, one_mul]
  apply Nat.le_of_add_le_add_right (b := ∑ _g : {g : G // g ∉ N}, 1)
  exact (Nat.add_le_add_left hout _).trans
    (hm.le.trans (hG.trans (by simpa using hone.symm.le)))

/-- In a faithful transitive abelian action, fixing even one point forces
the identity. -/
private theorem trivial_of_fix [FaithfulSMul G S] (N : Subgroup G)
    [IsPretransitive N S] [IsMulCommutative N] {g : G} (hg : g ∈ N)
    {x : S} (hx : g • x = x) : g = 1 := by
  have h : (⟨g, hg⟩ : N) = 1 :=
    (SolvablePrime.regular (N := N) x).injective (hx.trans (one_smul N x).symm)
  exact congrArg Subtype.val h

/-- A regular subgroup containing every derangement is normal, because
conjugation preserves derangements. -/
private theorem normal [FaithfulSMul G S] (N : Subgroup G)
    [IsPretransitive N S] [IsMulCommutative N]
    (hd : ∀ g : G, (∀ x : S, g • x ≠ x) → g ∈ N) : N.Normal where
  conj_mem n hn g := by
    by_cases h : n = 1
    · simp [h]
    apply hd
    intro x hx
    apply h
    apply trivial_of_fix (S := S) N hn (x := g⁻¹ • x)
    apply MulAction.injective g
    simpa only [mul_smul, smul_inv_smul] using hx

/-- If a permutation outside the regular subgroup squares into it, it is
an involution. Its entire coset then consists of involutions, so it acts
by inversion followed by a translation in regular coordinates. -/
private theorem signed_coordinates [FaithfulSMul G S] [Nonempty S] (N : Subgroup G)
    [IsPretransitive N S] [IsMulCommutative N] [N.Normal]
    (hd : ∀ g : G, (∀ x : S, g • x ≠ x) → g ∈ N) :
    ∃ (A : Type u) (_ : AddCommGroup A) (e : A ≃ S), ∀ g : G, g * g ∈ N →
      IsSigned (fun x => e.symm (g • e x)) := by
  let π := QuotientGroup.mk' N
  have ker (g : G) : π g = 1 ↔ g ∈ N := QuotientGroup.eq_one_iff g
  have hinv (g : G) (hg : π g ≠ 1) (hs : π g * π g = 1) : g⁻¹ = g := by
    have hout : g ∉ N := mt (ker g).mpr hg
    obtain ⟨x, hx⟩ := not_forall.mp (mt (hd g) hout)
    have hfix : (g * g) • x = x := by rw [mul_smul, not_not.mp hx, not_not.mp hx]
    apply inv_eq_of_mul_eq_one_right
    exact trivial_of_fix N ((ker _).mp (by rw [map_mul, hs])) hfix
  let : CommGroup N := { (inferInstance : Group N) with mul_comm := mul_comm' }
  obtain ⟨z⟩ := ‹Nonempty S›
  let e : Additive N ≃ S := Additive.toMul.trans
    (Equiv.ofBijective (fun n : N => n • z) (SolvablePrime.regular z))
  refine ⟨Additive N, inferInstance, e, ?_⟩
  intro g hgg
  by_cases hg : π g = 1
  · let n : N := ⟨g, (ker g).mp hg⟩
    refine ⟨Additive.ofMul n, Or.inl (funext fun x => e.symm_apply_eq.mpr ?_)⟩
    change n • x.toMul • z = (x.toMul * n) • z
    rw [mul_comm, mul_smul]
  have hs : π g * π g = 1 := by rw [← map_mul]; exact (ker _).mpr hgg
  have hflip (n : N) : g * n.val = n.val⁻¹ * g := by
    have hπ : π (g * n.val) = π g := by rw [map_mul, (ker _).mpr n.property, mul_one]
    have h := hinv (g * n.val) (by rwa [hπ]) (by rwa [hπ])
    exact h.symm.trans (by rw [mul_inv_rev, hinv g hg hs])
  obtain ⟨a, ha⟩ := exists_smul_eq N z (g • z)
  refine ⟨Additive.ofMul a, Or.inr (funext fun x => e.symm_apply_eq.mpr ?_)⟩
  change g • x.toMul.val • z = (x.toMul.val⁻¹ * a.val) • z
  rw [← mul_smul, hflip, mul_smul, ← ha]
  exact (mul_smul _ _ _).symm

/-- Three elements whose square transports are derangements have a
simultaneous signed translation model whenever all derangements commute. -/
theorem signed [Finite G] [Finite S] [Nonempty S] [FaithfulSMul G S]
    [IsPretransitive G S] (p q r : G)
    (hcomm : ∀ g h : G, (∀ x : S, g • x ≠ x) → (∀ x : S, h • x ≠ x) → g * h = h * g)
    (hp : ∀ x : S, (r * p) • x ≠ x) (hq : ∀ x : S, (r⁻¹ * q) • x ≠ x)
    (hr : ∀ x : S, (q * p⁻¹) • x ≠ x) :
    ∃ (A : Type u) (_ : AddCommGroup A) (e : A ≃ S),
      IsSigned (fun x => e.symm (p • e x)) ∧ IsSigned (fun x => e.symm (q • e x)) ∧
      IsSigned (fun x => e.symm (r • e x)) := by
  let D := {g : G | ∀ x : S, g • x ≠ x}
  let N := Subgroup.closure D
  have hd (g : G) (h : ∀ x : S, g • x ≠ x) : g ∈ N := Subgroup.subset_closure h
  have : IsMulCommutative N :=
    Subgroup.isMulCommutative_closure (fun g hg h hh _ => hcomm g h hg hh)
  have : IsPretransitive N S := transitive N hd
  have : N.Normal := normal N hd
  let π := QuotientGroup.mk' N
  have ker (g : G) : π g = 1 ↔ g ∈ N := QuotientGroup.eq_one_iff g
  have h1 := (ker _).mpr (hd _ hp)
  have h2 := (ker _).mpr (hd _ hq)
  have h3 := (ker _).mpr (hd _ hr)
  rw [map_mul] at h1
  rw [map_mul, map_inv, inv_mul_eq_one] at h2
  rw [map_mul, map_inv, mul_inv_eq_one] at h3
  obtain ⟨A, hA, e, he⟩ := signed_coordinates N hd
  rw [h2, h3] at h1
  refine ⟨A, hA, e, he p ?_, he q ?_, he r ?_⟩ <;>
    rw [← ker, map_mul] <;> simp only [h2, h3, h1]

end DerangementAction

namespace K4Cover

variable {d : ℕ}

/-- Pairwise commutativity restricted to the elements of the monodromy
that have no fixed sheet. -/
def CommutingDerangements (σ : Labels d) : Prop :=
  ∀ g h : monodromyGroup σ, (∀ x, g.val x ≠ x) → (∀ x, h.val x ≠ x) → g * h = h * g

/-- In a connected cover, commuting derangements suffice to force a short
simple cycle, with no restriction on the number of sheets. -/
theorem exists_short_cycle_of_commuting_derangements (σ : Labels d)
    (hconn : (graph σ).Connected) (hσ : CommutingDerangements σ) :
    ∃ (v : Fin 4 × Fin d) (w : (graph σ).Walk v v),
      w.IsCycle ∧ (w.length = 4 ∨ w.length = 8 ∨ w.length = 16) := by
  obtain ⟨v⟩ := hconn.nonempty
  have hd : 0 < d := lt_of_le_of_lt (Nat.zero_le _) v.2.isLt
  let : Nonempty (Fin d) := ⟨v.2⟩
  let : IsPretransitive (monodromyGroup σ) (Fin d) :=
    ⟨(connected_iff_transitive hd σ).mp hconn⟩
  let p := rootedLabel σ 1 2 (by decide)
  let q := rootedLabel σ 1 3 (by decide)
  let r := rootedLabel σ 2 3 (by decide)
  let T := starEmbedding σ id Function.injective_id p.val q.val r.val
    (fun _ => rfl) (fun _ => rfl) (fun _ => rfl)
  by_contra hn
  have hp (x : Fin d) : (r * p) • x ≠ x := by
    intro h
    change r.val (p.val x) = x at h
    have e := T.e23 (p.val x)
    rw [h] at e
    exact hn (T.square 1 2 3 (by decide) x _ (T.e12 x) e)
  have hq (x : Fin d) : (r⁻¹ * q) • x ≠ x := by
    intro h
    have e := T.e23 x
    change r.val.symm (q.val x) = x at h
    rw [← r.val.symm_apply_eq.mp h] at e
    exact hn (T.square 1 3 2 (by decide) x _ (T.e13 x) e.symm)
  have hr (x : Fin d) : (q * p⁻¹) • x ≠ x := by
    intro h
    change q.val (p.val.symm x) = x at h
    have e := T.e12 (p.val.symm x)
    have f := T.e13 (p.val.symm x)
    rw [Equiv.apply_symm_apply] at e
    rw [h] at f
    exact hn (T.square 2 1 3 (by decide) x _ e.symm f)
  obtain ⟨A, hA, e, sp, sq, sr⟩ := DerangementAction.signed p q r hσ hp hq hr
  let f (g : monodromyGroup σ) (x : A) := e.symm (g.val (e x))
  have he (g : monodromyGroup σ) (x : A) : g.val (e x) = e (f g x) :=
    (e.apply_symm_apply _).symm
  exact hn ((starEmbedding σ e e.injective (f p) (f q) (f r) (he p) (he q) (he r)).signed sp sq sr)

end K4Cover
end Erdos64
