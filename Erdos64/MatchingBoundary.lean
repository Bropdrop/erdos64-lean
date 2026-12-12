module

public import Erdos64.MatchingQuotient

@[expose] public section

/-!
# Matching cuts from shortest cycles

A nonempty cut meeting each vertex at most once is automatically
disjoint from all triangles. A shortest cycle whose vertices have degree
three gives such a cut in any graph without a dyadic cycle.
-/

namespace Erdos64

variable {V : Type} {G : SimpleGraph V} {n : ℕ}

namespace AdmissibleMatching

/-- Encode the nonempty matching cut specified by `side` as an admissible
involution. Two vertices of a triangle lie on the same side, so its
remaining vertex cannot see both of them across this cut. -/
theorem exists_of_side (side : V → Bool)
    (hone : ∀ x y z, G.Adj x y → side x ≠ side y → G.Adj x z → side x ≠ side z → y = z)
    (hcross : ∃ x y, G.Adj x y ∧ side x ≠ side y) :
    ∃ f, AdmissibleMatching G f ∧ ∀ x y, G.Adj x y → (f x = y ↔ side x ≠ side y) := by
  classical
  have choose_mate (x : V) :
      ∃ y, (y = x ∧ ∀ z, G.Adj x z → side x = side z) ∨ (G.Adj x y ∧ side x ≠ side y) := by
    by_cases h : ∃ y, G.Adj x y ∧ side x ≠ side y
    · obtain ⟨y, hy⟩ := h
      exact ⟨y, .inr hy⟩
    exact ⟨x, .inl ⟨rfl, fun z hz => by_contra fun hn => h ⟨z, hz, hn⟩⟩⟩
  choose f hf using choose_mate
  have edge (x : V) (hx : f x ≠ x) : G.Adj x (f x) ∧ side x ≠ side (f x) :=
    (hf x).resolve_left (fun h => hx h.1)
  have spec (x y : V) (h : G.Adj x y) : f x = y ↔ side x ≠ side y := by
    constructor
    · rintro rfl
      exact (edge x h.ne.symm).2
    · intro hxy
      obtain ⟨hx, hx'⟩ := (hf x).resolve_left (fun heq => hxy (heq.2 y h))
      exact hone x _ y hx hx' h hxy
  refine ⟨f, ⟨?_, fun x hx => (edge x hx).1, ?_, ?_⟩, spec⟩
  · intro x
    by_cases h : f x = x
    · rw [h, h]
    exact (spec _ _ (edge x h).1.symm).mpr (edge x h).2.symm
  · intro x hx z hxz hyz
    obtain ⟨hxy, hs⟩ := edge x hx
    by_cases h : side x = side z
    · exact hxz.ne (hone _ _ _ hxy.symm hs.symm hyz (h ▸ hs.symm))
    exact hyz.ne (hone _ _ _ hxy hs hxz h)
  · obtain ⟨x, y, hxy, hs⟩ := hcross
    exact ⟨x, by rw [(spec x y hxy).mpr hs]; exact hxy.ne.symm⟩

end AdmissibleMatching

namespace CycleSequence

/-- Indicator of the vertices visited by this cyclic enumeration. -/
noncomputable def onSide (C : CycleSequence G.Adj n) (x : V) : Bool := by
  classical
  exact decide (∃ i < n, C.vertex i = x)

theorem onSide_iff (C : CycleSequence G.Adj n) (x : V) :
    C.onSide x = true ↔ ∃ i < n, C.vertex i = x := by
  classical
  simp [onSide]

private def shift (C : CycleSequence G.Adj n) (i t : ℕ) := C.vertex ((i+t)%n)

private theorem shift_zero (C : CycleSequence G.Adj n) {i : ℕ} (hi : i < n) :
    C.shift i 0 = C.vertex i := by simp [shift, Nat.mod_eq_of_lt hi]

private theorem shift_inj (C : CycleSequence G.Adj n) (i : ℕ) {s t : ℕ}
    (hs : s < n) (ht : t < n) (he : C.shift i s = C.shift i t) : s = t := by
  have hn : 0 < n := by omega
  have h := C.vertex_injective (Nat.mod_lt _ hn) (Nat.mod_lt _ hn) he
  have hmod : s % n = t % n := Nat.ModEq.add_left_cancel' i h
  rwa [Nat.mod_eq_of_lt hs, Nat.mod_eq_of_lt ht] at hmod

private theorem shift_adj (C : CycleSequence G.Adj n) (i t : ℕ) :
    G.Adj (C.shift i t) (C.shift i (t+1)) := by
  have hn := C.length_ge
  have h := C.adjacent ((i+t)%n) (Nat.mod_lt _ (by omega))
  rw [Nat.mod_add_mod, Nat.add_assoc] at h
  exact h

private theorem short_arc {i j : ℕ} (hi : i < n) (hj : j < n) (hne : i ≠ j) :
    ∃ d, 0 < d ∧ 2*d ≤ n ∧ ((i+d)%n = j ∨ (j+d)%n = i) := by
  have aux {a b : ℕ} (ha : a < n) (hb : b < n) (hab : a < b) :
      ∃ d, 0 < d ∧ 2*d ≤ n ∧ ((a+d)%n = b ∨ (b+d)%n = a) := by
    by_cases hd : 2*(b-a) ≤ n
    · refine ⟨b-a, by omega, hd, Or.inl ?_⟩
      rw [show a+(b-a) = b by omega, Nat.mod_eq_of_lt hb]
    refine ⟨n-(b-a), by omega, by omega, Or.inr ?_⟩
    rw [show b+(n-(b-a)) = a+n by omega, Nat.add_mod_right, Nat.mod_eq_of_lt ha]
  rcases lt_or_gt_of_ne hne with h | h
  · exact aux hi hj h
  · obtain ⟨d, hd, hu, hor⟩ := aux hj hi h
    exact ⟨d, hd, hu, hor.symm⟩

private theorem no_chord (C : CycleSequence G.Adj n)
    (hshort : ∀ m, CycleSequence G.Adj m → n ≤ m)
    {i d : ℕ} (hd : 0 < d) (hu : 2*d ≤ n) (hadj : G.Adj (C.shift i d) (C.shift i 0)) :
    d = 1 := by
  by_contra h
  have D : CycleSequence G.Adj (d+1) := {
    length_ge := by omega
    vertex := C.shift i
    vertex_injective := fun {_ _} hr hs => C.shift_inj i (by omega) (by omega)
    adjacent := by
      intro r hr
      by_cases he : r = d
      · rw [he, Nat.mod_self]
        exact hadj
      · rw [Nat.mod_eq_of_lt (by omega : r+1 < d+1)]
        exact C.shift_adj i r
  }
  have := hshort _ D
  omega

/-- A path of two edges through an extra vertex would close a cycle
with the shorter arc. The three-vertex exception is handled separately. -/
private theorem no_extra (C : CycleSequence G.Adj n)
    (hshort : ∀ m, CycleSequence G.Adj m → n ≤ m) (hg : 5 ≤ n)
    {i d : ℕ} (hd : 0 < d) (hu : 2*d ≤ n)
    {x : V} (hx : C.onSide x ≠ true)
    (ha : G.Adj x (C.shift i 0)) (hb : G.Adj x (C.shift i d)) : False := by
  have hne (t : ℕ) : C.shift i t ≠ x :=
    fun he => hx ((C.onSide_iff x).mpr ⟨_, Nat.mod_lt (i+t) (by omega : 0 < n), he⟩)
  have D : CycleSequence G.Adj (d+2) := {
    length_ge := by omega
    vertex := fun r => if r = d+1 then x else C.shift i r
    vertex_injective := by
      intro r s hr hs he
      split at he <;> split at he
      · omega
      · exact False.elim (hne _ he.symm)
      · exact False.elim (hne _ he)
      · exact C.shift_inj i (by omega) (by omega) he
    adjacent := by
      intro r hr
      by_cases h : r = d+1
      · rw [h, Nat.mod_self, ite_eq_left rfl, ite_eq_right (by omega : 0 ≠ d+1)]
        exact ha
      rw [Nat.mod_eq_of_lt (by omega : r+1 < d+2), ite_eq_right h]
      split
      · rw [show r = d by omega]
        exact hb.symm
      · exact C.shift_adj i r
  }
  have := hshort _ D
  omega

private theorem shift_side (C : CycleSequence G.Adj n) (i t : ℕ) :
    C.onSide (C.shift i t) = true := by
  have hn := C.length_ge
  exact (C.onSide_iff _).mpr ⟨_, Nat.mod_lt (i+t) (by omega : 0 < n), rfl⟩

private theorem unique_inside (C : CycleSequence G.Adj n)
    (hfree : ¬ HasDyadicCycle G) (hshort : ∀ m, CycleSequence G.Adj m → n ≤ m)
    {x y z : V} (hx : C.onSide x ≠ true) (hy : C.onSide y = true) (hz : C.onSide z = true)
    (hxy : G.Adj x y) (hxz : G.Adj x z) : y = z := by
  have hn := C.length_ge
  have hn4 : n ≠ 4 := by
    intro h
    obtain ⟨v, p, hp, hlen⟩ := C.exists_isCycle
    exact hfree ⟨2, v, p, by decide, hp, hlen.trans h⟩
  have aux (i d : ℕ) (hd : 0 < d) (hu : 2*d ≤ n)
      (ha : G.Adj x (C.shift i 0)) (hb : G.Adj x (C.shift i d)) : False := by
    by_cases h : 5 ≤ n
    · exact C.no_extra hshort h hd hu hx ha hb
    have hg : n = 3 := by omega
    have hd1 : d = 1 := by omega
    subst d
    have hlast : C.shift i (2 + 1) = C.shift i 0 := by
      unfold shift
      rw [show 2+1 = n by omega, Nat.add_mod_right, Nat.add_zero]
    have ha' := C.shift_adj i 2
    rw [hlast] at ha'
    have hne : C.shift i 0 ≠ C.shift i 1 :=
      fun he => by have := C.shift_inj i (by omega : 0 < n) (by omega : 1 < n) he; omega
    have he := commonNeighbor_unique_of_no_dyadic hfree hne ha.symm hb.symm
      ha'.symm (C.shift_adj i 1)
    exact hx (he ▸ C.shift_side i 2)
  obtain ⟨i, hi, rfl⟩ := (C.onSide_iff _).mp hy
  obtain ⟨j, hj, rfl⟩ := (C.onSide_iff _).mp hz
  by_cases he : i = j
  · rw [he]
  obtain ⟨d, hd, hu, hor⟩ := short_arc hi hj he
  rcases hor with h | h
  · exact False.elim (aux i d hd hu (by rwa [C.shift_zero hi]) (by rwa [shift, h]))
  · exact False.elim (aux j d hd hu (by rwa [C.shift_zero hj]) (by rwa [shift, h]))

private theorem inside_neighbors (C : CycleSequence G.Adj n)
    (hshort : ∀ m, CycleSequence G.Adj m → n ≤ m) {i : ℕ} (hi : i < n) {y : V}
    (hadj : G.Adj (C.vertex i) y) (hy : C.onSide y = true) :
    y = C.shift i 1 ∨ y = C.shift i (n-1) := by
  obtain ⟨j, hj, rfl⟩ := (C.onSide_iff _).mp hy
  have hne : i ≠ j := fun h => hadj.ne (congrArg C.vertex h)
  obtain ⟨d, hd, hu, hor⟩ := short_arc hi hj hne
  rcases hor with h | h
  · have hd1 : d = 1 := C.no_chord hshort (i := i) hd hu
      (by rw [C.shift_zero hi, shift, h]; exact hadj.symm)
    left
    rw [← hd1, shift, h]
  · have hd1 : d = 1 := C.no_chord hshort (i := j) hd hu
      (by rw [C.shift_zero hj, shift, h]; exact hadj)
    right
    unfold shift
    rw [← h, Nat.mod_add_mod, show j+d+(n-1) = j+n by omega, Nat.add_mod_right, Nat.mod_eq_of_lt hj]

variable [Fintype V] [DecidableRel G.Adj]

/-- Each degree-three vertex of a shortest cycle has exactly one edge
leaving it. Other vertices may have arbitrary degree. -/
theorem unique_outside (C : CycleSequence G.Adj n)
    (hshort : ∀ m, CycleSequence G.Adj m → n ≤ m) {i : ℕ} (hi : i < n)
    (hc : G.degree (C.vertex i) = 3) :
    ∃! z, G.Adj (C.vertex i) z ∧ C.onSide z ≠ true := by
  classical
  let x := C.vertex i
  let a := C.shift i 1
  let b := C.shift i (n-1)
  let N := G.neighborFinset x
  have hn := C.length_ge
  have hcard : N.card = 3 := hc
  have hab : a ≠ b := by
    intro he
    have := C.shift_inj i (by omega : 1 < n) (by omega : n-1 < n) he
    omega
  have ha : a ∈ N := (G.mem_neighborFinset x a).mpr (by
    have h := C.shift_adj i 0
    rw [C.shift_zero hi] at h
    exact h)
  have hb : b ∈ N := (G.mem_neighborFinset x b).mpr (by
    have h := (C.shift_adj i (n-1)).symm
    have he : C.shift i (n-1+1) = C.vertex i := by
      unfold shift
      rw [show n-1+1 = n by omega, Nat.add_mod_right, Nat.mod_eq_of_lt hi]
    rw [he] at h
    exact h)
  have hcard' : ((N.erase a).erase b).card = 1 := by
    rw [Finset.card_erase_of_mem (Finset.mem_erase.mpr ⟨hab.symm, hb⟩),
      Finset.card_erase_of_mem ha, hcard]
  obtain ⟨z, hz⟩ := Finset.card_eq_one.mp hcard'
  have spec (w : V) :
      w ∈ (N.erase a).erase b ↔ G.Adj (C.vertex i) w ∧ C.onSide w ≠ true := by
    rw [Finset.mem_erase, Finset.mem_erase]
    constructor
    · rintro ⟨hwb, hwa, hw⟩
      have hw' := (G.mem_neighborFinset x w).mp hw
      exact ⟨hw', fun he => (C.inside_neighbors hshort hi hw' he).elim hwa hwb⟩
    · rintro ⟨hw, he⟩
      exact ⟨fun h => he (h ▸ C.shift_side i (n-1)),
        fun h => he (h ▸ C.shift_side i 1), (G.mem_neighborFinset x w).mpr hw⟩
  refine ⟨z, (spec z).mp (by rw [hz]; simp), ?_⟩
  intro w hw
  have h := (spec w).mpr hw
  rwa [hz, Finset.mem_singleton] at h

end CycleSequence

namespace AdmissibleMatching

variable [Fintype V] [DecidableRel G.Adj]

/-- Every shortest cycle all of whose vertices have degree three gives a
matching cut. The proof includes a triangle and permits irregular vertices
off the cycle. -/
theorem exists_of_cycle (C : CycleSequence G.Adj n) (hfree : ¬ HasDyadicCycle G)
    (hshort : ∀ m, CycleSequence G.Adj m → n ≤ m)
    (hcubic : ∀ i < n, G.degree (C.vertex i) = 3) :
    ∃ f, AdmissibleMatching G f ∧
      ∀ x y, G.Adj x y → (f x = y ↔ C.onSide x ≠ C.onSide y) := by
  apply exists_of_side C.onSide
  · intro x y z hxy hy hxz hz
    by_cases hx : C.onSide x = true
    · rw [hx] at hy hz
      obtain ⟨i, hi, rfl⟩ := (C.onSide_iff _).mp hx
      exact (C.unique_outside hshort hi (hcubic i hi)).unique ⟨hxy, hy.symm⟩ ⟨hxz, hz.symm⟩
    · have h (w : V) (hw : C.onSide x ≠ C.onSide w) : C.onSide w = true := by
        cases he : C.onSide w
        · exact False.elim (hw ((Bool.eq_false_iff.mpr hx).trans he.symm))
        · rfl
      exact C.unique_inside hfree hshort hx (h _ hy) (h _ hz) hxy hxz
  · have hn := C.length_ge
    have h0 : 0 < n := by omega
    obtain ⟨z, ⟨hadj, hz⟩, _⟩ := C.unique_outside hshort h0 (hcubic 0 h0)
    exact ⟨_, z, hadj, fun h => hz (h.symm.trans ((C.onSide_iff _).mpr ⟨0, h0, rfl⟩))⟩

/-- A cubic graph with a cycle and no power-of-two cycle admits a matching
cut. The starting cycle need not be shortest. -/
theorem exists_of_cubic (hcubic : ∀ x, G.degree x = 3) (hfree : ¬ HasDyadicCycle G)
    (hcycle : ∃ n, Nonempty (CycleSequence G.Adj n)) :
    ∃ (side : V → Bool) (f : V → V), AdmissibleMatching G f ∧
      ∀ x y, G.Adj x y → (f x = y ↔ side x ≠ side y) := by
  classical
  obtain ⟨C⟩ := Nat.find_spec hcycle
  exact ⟨C.onSide, exists_of_cycle C hfree (fun m D => Nat.find_min' hcycle ⟨D⟩)
    (fun i _ => hcubic (C.vertex i))⟩

end AdmissibleMatching
end Erdos64
